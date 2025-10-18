import smtplib
from celery import shared_task
from django.template import Template, Context
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from api_configuration.models import AlertTrigger
from api_configuration.models.email_model import Email
from api_audit.models.alert_trigger_log import AlertTriggerLog
from api_email.utils.render_template import render_template
from api_configuration.utils.fernet_utils import decrypt_password
from google.cloud import bigquery
from api_security.models import Incident, Cluster, IncidentDetail, InstrumentType, EntryMethod

def calculate_severity(pct):
    if pct > 20:
        return "C"
    elif pct > 10:
        return "H"
    elif pct > 5:
        return "M"
    return "L"

@shared_task
def send_alert_email_task(alert_trigger_id):
    try:
        
        alert_trigger = AlertTrigger.objects.get(alert_trigger_id=alert_trigger_id)
        client = bigquery.Client(project="ai-insights-hub")
        rcquery = f"AND b.Cod_Respuesta_Autorizacion={alert_trigger.response_code} "
        nrquery = f"AND b.Nro_Rechazo_Interno='{alert_trigger.internal_rejection_code}' "
        thquery = f"AND ROUND(b.Total_Rechazos / c.Total_Cluster * 100, 2)>={alert_trigger.threshold_value} "
        if alert_trigger.response_code == "*": rcquery= ""
        if (alert_trigger.internal_rejection_code == "*"): nrquery=""
        if (alert_trigger.threshold_type== "AB"): thquery = f"AND b.Total_Rechazos>={alert_trigger.threshold_value} "
        query = f"""
        WITH base AS (
            SELECT
                CLUSTER,
                Cod_Respuesta_Autorizacion,
                Nro_Rechazo_Interno,
                COUNT(*) AS Total_Rechazos,
                SUM(SAFE_CAST(Monto_Autoriz_Moneda_Orig AS FLOAT64)) AS Monto_ARS
            FROM
                `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            GROUP BY
                CLUSTER, Cod_Respuesta_Autorizacion, Nro_Rechazo_Interno
            ),
            totales_cluster AS (
            SELECT
                CLUSTER,
                SUM(Total_Rechazos) AS Total_Cluster
            FROM base
                GROUP BY CLUSTER
            ),
            total_global AS (
                SELECT SUM(Total_Rechazos) AS Total_Global FROM base
            )
            SELECT
                b.CLUSTER,
                b.Cod_Respuesta_Autorizacion,
                b.Nro_Rechazo_Interno,
                b.Total_Rechazos,
                ROUND(b.Monto_ARS, 2) AS Monto_ARS,
                ROUND(b.Monto_ARS / 1255.74, 2) AS Monto_USD,
                ROUND(b.Total_Rechazos / c.Total_Cluster * 100, 2) AS Tasa_Rechazo_Cluster_Pct,
                ROUND(b.Total_Rechazos / g.Total_Global * 100, 2) AS Tasa_Rechazo_Global_Pct
            FROM
                base b
            JOIN
                totales_cluster c ON b.CLUSTER = c.CLUSTER,
                total_global g
            WHERE 
                b.CLUSTER={alert_trigger.cluster.cluster_id} 
                {rcquery}
                {nrquery}
                {thquery}
            ORDER BY
            b.CLUSTER, Tasa_Rechazo_Cluster_Pct DESC;
        """
        query_job = client.query(query)
        results = query_job.result()
        rows = list(results)
        for row in rows:
            row["CLUSTER"]
            cluster_instance = Cluster.objects.filter(cluster_id=row["CLUSTER"]).first()
            incident = Incident.objects.create(
                cluster=cluster_instance,
                response_code=row["Cod_Respuesta_Autorizacion"],
                internal_rejection_code=row["Nro_Rechazo_Interno"],
                total_rejections=row["Total_Rechazos"],
                amount_ars=row["Monto_ARS"],
                amount_usd=row["Monto_USD"],
                cluster_rejection_rate=row["Tasa_Rechazo_Cluster_Pct"],
                global_rejection_rate=row["Tasa_Rechazo_Global_Pct"],
                error_code=f"{row['Cod_Respuesta_Autorizacion']}-{row['Nro_Rechazo_Interno']}",
                description=f"Incidente por rechazo global > umbral en cluster {cluster_instance.description}",
                severity = calculate_severity(row["Tasa_Rechazo_Global_Pct"]),
                status=Incident.NEW,                      # "NW"
                cause="N/A",
                proposed_solution="N/A",
                assigned_to_id=1,                         # ForeignKey directo usando ID
                business_unit_id=1,
                incident_type=Incident.TRANSACTIONS_INCLUDED,  # "TI"
                # Puedes agregar lógica aquí para severidad, unidad de negocio o equipo
            )
            rcquery = f"AND b.Cod_Respuesta_Autorizacion={incident.response_code} "
            nrquery = f"AND b.Nro_Rechazo_Interno='{incident.internal_rejection_code}' "            
            queryd = f"""WITH base AS (
                        SELECT
                            CLUSTER,
                            Cod_Respuesta_Autorizacion,
                            Cod_Metodo_Ingreso_Movimiento,
                            Responder,
                            Cod_Respuesta_Iss,
                            Cod_Respuesta_ACQ,
                            Instrm_Typ,
                            Nro_Rechazo_Interno,
                            catRespuesta,
                            Mti,
                            Originator
                        FROM
                            `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2` b
                        WHERE
                            b.CLUSTER={alert_trigger.cluster.cluster_id} 
                            {rcquery}
                            {nrquery}
                        ),
                        patrones AS (
                        SELECT
                            CLUSTER AS Cluster,
                            COUNT(*) OVER (PARTITION BY CLUSTER) AS Tamano_Cluster,
                            Cod_Respuesta_Autorizacion,
                            Cod_Metodo_Ingreso_Movimiento,
                            Responder,
                            Cod_Respuesta_Iss,
                            Cod_Respuesta_ACQ,
                            Instrm_Typ,
                            Nro_Rechazo_Interno,
                            catRespuesta,
                            COUNT(*) AS Frecuencia,    
                            -- Mode para Mti y Originator (por combinación exacta)
                            ARRAY_AGG(Mti IGNORE NULLS ORDER BY Mti LIMIT 1)[OFFSET(0)] AS Mti,
                            ARRAY_AGG(Originator IGNORE NULLS ORDER BY Originator LIMIT 1)[OFFSET(0)] AS Originator
                        FROM base
                        GROUP BY
                            CLUSTER,
                            Cod_Respuesta_Autorizacion,
                            Cod_Metodo_Ingreso_Movimiento,
                            Responder,
                            Cod_Respuesta_Iss,
                            Cod_Respuesta_ACQ,
                            Instrm_Typ,
                            Nro_Rechazo_Interno,
                            catRespuesta
                        ),
                        con_descripcion AS (
                        SELECT
                            p.*,
                            d.Descripcion AS Descripcion_Cod_Respuesta_Autorizacion
                        FROM
                            patrones p
                        LEFT JOIN `ai-insights-hub.teradata_transacciones_pru.cod_respuesta_autorizacion_colores` d
                            ON CAST(p.Cod_Respuesta_Autorizacion AS STRING) = CAST(d.Codigo AS STRING)
                        )
                        SELECT *
                        FROM con_descripcion;                        
            """
            query_jobd = client.query(queryd)
            resultsd = query_jobd.result()
            rowsd = list(resultsd)
            for d in rowsd:
                try:
                    entry_instance = EntryMethod.objects.filter(entry_method_code=str(d["Cod_Metodo_Ingreso_Movimiento"])).first() if d["Cod_Metodo_Ingreso_Movimiento"] else None
                    instr_instance = InstrumentType.objects.filter(instrument_type_id=str(d["Instrm_Typ"])).first() if d["Instrm_Typ"] else None

                    IncidentDetail.objects.create(
                        incident=incident,
                        description=d["Descripcion_Cod_Respuesta_Autorizacion"] or "",
                        cluster=cluster_instance,
                        frequency=d["Frecuencia"],
                        entry_method_code=entry_instance,
                        responder=int(d["Responder"]) if d["Responder"] else None,
                        response_code=str(d["Cod_Respuesta_Autorizacion"]),
                        iss_response_code=d.get("Cod_Respuesta_Iss") or None,
                        acq_response_code=d.get("Cod_Respuesta_ACQ") or None,
                        instrument_type=instr_instance,
                        mti=int(d["Mti"]) if d["Mti"] else None,
                        internal_rejection_code=d.get("Nro_Rechazo_Interno") or None
                    )
                except Exception as e:
                    print(f"Error creando detalle para incidente {incident.incident_id}: {e}")
            template = alert_trigger.email_template            
            dynamic_data = {
                "cluster": cluster_instance.description,
                "cluster_rejection_rate": f"{alert_trigger.threshold_value}%",
                "response_code": row["Cod_Respuesta_Autorizacion"],
                "internal_rejection_code": row["Nro_Rechazo_Interno"],
                "total_rejections": row["Total_Rechazos"],
            }
            subject = render_template(template.subject, dynamic_data)
            body = render_template(template.body, dynamic_data)

            recipients = [
                email.strip()
                for email in alert_trigger.recipient_emails.split(",")
                if email.strip()
            ]
            if not recipients:
                raise Exception("No hay destinatarios válidos en recipient_emails.")
            # Obtener la configuración SMTP activa (por ahora usamos la primera disponible)
            try:
                smtp_config = Email.objects.order_by("email_id").last()
            except Email.DoesNotExist:
                raise Exception("No hay configuración SMTP disponible.")

            if not smtp_config.auth_password.startswith("gAAAA"):
                raise Exception("La contraseña SMTP no está encriptada correctamente.")

            decrypted_password = decrypt_password(smtp_config.auth_password)

            # Estructura de email
            msg = MIMEMultipart()
            msg["From"] = f"{smtp_config.sender_name} <{smtp_config.sender_email}>"
            msg["To"] = ", ".join(recipients)
            msg["Subject"] = subject
            if smtp_config.sender_reply_to:
                msg.add_header("Reply-To", smtp_config.sender_reply_to)

            msg.attach(MIMEText(body, "plain"))

            # Configurar conexión SMTP
            if smtp_config.server_security == "SSL":
                server = smtplib.SMTP_SSL(
                    smtp_config.server_host,
                    smtp_config.server_port,
                    timeout=smtp_config.server_timeout,
                )
            else:
                server = smtplib.SMTP(
                    smtp_config.server_host,
                    smtp_config.server_port,
                    timeout=smtp_config.server_timeout,
                )
                if smtp_config.server_security == "TLS":
                    server.starttls()

            server.login(smtp_config.auth_username, decrypted_password)
            server.send_message(msg)
            server.quit()

            AlertTriggerLog.objects.create(
                trigger=alert_trigger,
                success=True,
                variables_used=dynamic_data,
            )
    except Exception as e:
        AlertTriggerLog.objects.create(
            trigger=alert_trigger,
            success=False,
            error_message=str(e),
            variables_used=dynamic_data,
        )
        raise
