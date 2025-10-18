from common.csv_loader import CSVLoader
from google.cloud import bigquery

columna_monto = "Monto_Autoriz_Moneda_Orig"


def cargar_dataframe_cluster(cluster: str):
    df = CSVLoader.get_dataexcel()
    cluster = int(cluster)
    df_filtrado = df[df["CLUSTER"] == cluster]
    return df_filtrado


def cargar_dataframe_completo():
    return CSVLoader.get_dataframe()


def cargar_dataframe_filtrado(cluster: str):
    """
    Retorna un DataFrame filtrado por nombre de cluster.

    Args:
        nombre_cluster (str): El nombre del cluster a filtrar.

    Returns:
        pandas.DataFrame: Subconjunto del DataFrame con ese cluster.
    """
    df = CSVLoader.get_dataframe()
    df_filtrado = df[df["CLUSTER"] == cluster]
    return df_filtrado


### Big Query GCP
# Fig 1
def cargar_muestra_cluster(cluster: str):
    """
    Carga desde BigQuery solo los campos necesarios para generar el fig1.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: Datos filtrados por cluster.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT CLUSTER, {columna_monto}
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE cluster = {cluster_int}
    """
    return client.query(query).to_dataframe()


# Fig 2
def cargar_top_establecimientos(cluster: str):
    """
    Devuelve los 6 establecimientos más frecuentes del cluster y su porcentaje respecto al total.

    Args:
        cluster (str): Número del cluster (ej. '2', '4').

    Returns:
        pd.DataFrame: Establecimientos más frecuentes con columnas: Establecimiento, Frecuencia, Porcentaje.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH total AS (
            SELECT COUNT(*) AS total_establecimientos
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE cluster = {cluster_int}
        ),
        top_establecimientos AS (
            SELECT
                Denominacion_Establecimiento AS Establecimiento,
                COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE cluster = {cluster_int}
            GROUP BY Denominacion_Establecimiento
            ORDER BY Frecuencia DESC
            LIMIT 6
        )
        SELECT
            t.Establecimiento,
            t.Frecuencia,
            ROUND(t.Frecuencia / total.total_establecimientos * 100, 2) AS Porcentaje
        FROM top_establecimientos t
        CROSS JOIN total
    """

    return client.query(query).to_dataframe()


# Fig 3
def cargar_top_terminales(cluster: str):
    """
    Devuelve los 5 terminales más frecuentes del cluster y su porcentaje respecto al total.

    Args:
        cluster (str): Número del cluster (ej. '2', '4').

    Returns:
        pd.DataFrame: Terminales más frecuentes con columnas: Terminal, Frecuencia, Porcentaje.
    """

    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH terminal_counts AS (
            SELECT Nro_Terminal, COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
            GROUP BY Nro_Terminal
        ),
        total AS (
            SELECT SUM(Frecuencia) AS total_terminales FROM terminal_counts
        )
        SELECT 
            t.Nro_Terminal AS Terminal,
            t.Frecuencia,
            ROUND(t.Frecuencia / total.total_terminales * 100, 2) AS Porcentaje
        FROM terminal_counts t, total
        ORDER BY Frecuencia DESC
        LIMIT 5
    """

    return client.query(query).to_dataframe()


# Fig 4
def cargar_top_rubros(cluster: str):
    """
    Devuelve los 5 rubros más frecuentes del cluster y su porcentaje respecto al total.

    Args:
        cluster (str): Número del cluster (ej. '2', '4').

    Returns:
        pd.DataFrame: Rubros más frecuentes con columnas: Rubro, Frecuencia, Porcentaje.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH rubro_counts AS (
            SELECT Cod_Rubro, COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
            GROUP BY Cod_Rubro
        ),
        total AS (
            SELECT SUM(Frecuencia) AS total_rubros FROM rubro_counts
        )
        SELECT 
            r.Cod_Rubro AS Rubro,
            r.Frecuencia,
            ROUND(r.Frecuencia / total.total_rubros * 100, 2) AS Porcentaje
        FROM rubro_counts r, total
        ORDER BY Frecuencia DESC
        LIMIT 5
    """

    return client.query(query).to_dataframe()


# Fig 5
def cargar_top_instrumentos(cluster: str):
    """
    Devuelve los 5 tipos de instrumento más frecuentes del cluster y su porcentaje respecto al total.

    Args:
        cluster (str): Número del cluster (ej. '2', '4').

    Returns:
        pd.DataFrame: Instrumentos más frecuentes con columnas: Codigo, Frecuencia, Porcentaje.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH instrumento_counts AS (
            SELECT Instrm_Typ, COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
            GROUP BY Instrm_Typ
        ),
        total AS (
            SELECT SUM(Frecuencia) AS total_instr FROM instrumento_counts
        )
        SELECT 
            i.Instrm_Typ AS Codigo,
            i.Frecuencia,
            ROUND(i.Frecuencia / total.total_instr * 100, 2) AS Porcentaje
        FROM instrumento_counts i, total
        ORDER BY Frecuencia DESC
        LIMIT 5
    """

    return client.query(query).to_dataframe()


# Fig 6
def cargar_top_codigos_respuesta(cluster: str):
    """
    Devuelve los 8 códigos de respuesta más frecuentes del cluster y su porcentaje respecto al total.

    Args:
        cluster (str): Número del cluster (ej. '2', '4').

    Returns:
        pd.DataFrame: DataFrame con columnas: Codigo, Frecuencia, Porcentaje.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH codigos AS (
            SELECT CAST(Cod_Respuesta_Autorizacion AS STRING) AS Codigo, COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
            GROUP BY Codigo
        ),
        total AS (
            SELECT SUM(Frecuencia) AS total_codigos FROM codigos
        )
        SELECT 
            c.Codigo,
            c.Frecuencia,
            ROUND(c.Frecuencia / total.total_codigos * 100, 2) AS Porcentaje
        FROM codigos c, total
        ORDER BY Frecuencia DESC
        LIMIT 8
    """

    return client.query(query).to_dataframe()


# Fig 7
def cargar_transacciones_por_cluster():
    """
    Devuelve la cantidad de transacciones por cluster, ordenadas de mayor a menor.

    Returns:
        pd.DataFrame: DataFrame con columnas: Cluster, NumeroTransacciones.
    """
    client = bigquery.Client(project="ai-insights-hub")

    query = """
        SELECT
            CAST(CLUSTER AS STRING) AS Cluster,
            COUNT(*) AS NumeroTransacciones
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        GROUP BY CLUSTER
        ORDER BY NumeroTransacciones DESC
    """

    return client.query(query).to_dataframe()


# Fig 8
def cargar_montos_por_cluster():
    """
    Devuelve el monto total autorizado agrupado por cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas: Cluster, MontoTotal.
    """
    client = bigquery.Client(project="ai-insights-hub")

    query = f"""
        SELECT
            CAST(CLUSTER AS STRING) AS Cluster,
            SUM({columna_monto}) AS MontoTotal
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        GROUP BY CLUSTER
        ORDER BY MontoTotal DESC
    """

    return client.query(query).to_dataframe()


# Fig 9
def cargar_distribucion_monto_cluster():
    """
    Devuelve la distribución del monto autorizado por cluster (muestra una muestra representativa para evitar sobrecarga).

    Returns:
        pd.DataFrame: DataFrame con columnas 'CLUSTER' y 'Monto_Autorizado'
    """
    client = bigquery.Client(project="ai-insights-hub")

    query = """
        SELECT
            CLUSTER,
            Monto_Autoriz_Moneda_Orig AS Monto_Autorizado
        FROM
            `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE
            Monto_Autoriz_Moneda_Orig IS NOT NULL
            AND CLUSTER IS NOT NULL
            AND RAND() < 0.1  -- Toma un 10% de las filas aleatoriamente
    """

    return client.query(query).to_dataframe()


# Fig 10
def cargar_distribucion_horaria_cluster(cluster: str):
    """
    Devuelve el conteo de transacciones por hora para un cluster específico.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas 'hora' y 'transacciones'.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT
            CAST(Hora_Local_Autorizacion AS INT64) AS hora,
            COUNT(*) AS transacciones
        FROM
            `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE
            cluster = {cluster_int}
            AND Hora_Local_Autorizacion IS NOT NULL
            AND CAST(Hora_Local_Autorizacion AS INT64) >= 0
        GROUP BY
            hora
        ORDER BY
            hora
    """

    return client.query(query).to_dataframe()


# Fig 11
def cargar_top10_combinaciones_intentos(cluster: str):
    """
    Devuelve las 10 combinaciones con más intentos de transacción para un cluster específico,
    junto con la primera y última hora de intento.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas:
            Nro_Tarjeta, Reference_Number, Monto_Autoriz_Moneda_Orig, intentos, hora_inicio, hora_fin
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT 
            Nro_Tarjeta,
            Reference_Number,
            Monto_Autoriz_Moneda_Orig,
            COUNT(*) AS intentos,
            MIN(Hora_Host_Salida_Autoriz) AS hora_inicio,
            MAX(Hora_Host_Salida_Autoriz) AS hora_fin
        FROM
            `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE cluster = {cluster_int}
        GROUP BY Nro_Tarjeta, Reference_Number, Monto_Autoriz_Moneda_Orig
        ORDER BY intentos DESC
        LIMIT 10
    """

    return client.query(query).to_dataframe()


# Fig 12
def cargar_top5_metodos_ingreso(cluster: str):
    """
    Devuelve el top 5 métodos de ingreso de tarjeta con sus frecuencias y porcentaje para un cluster.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas Codigo, Frecuencia, Porcentaje
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH metodo_counts AS (
            SELECT Cod_Metodo_Ingreso_Movimiento AS Codigo, COUNT(*) AS Frecuencia
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE cluster = {cluster_int}
            GROUP BY Codigo
        ),
        total AS (
            SELECT SUM(Frecuencia) AS total_metodos FROM metodo_counts
        )
        SELECT 
            mc.Codigo,
            mc.Frecuencia,
            ROUND(mc.Frecuencia / total.total_metodos * 100, 2) AS Porcentaje
        FROM metodo_counts mc, total
        ORDER BY Frecuencia DESC
        LIMIT 5
    """

    return client.query(query).to_dataframe()


# Fig 13
def cargar_montos_por_hora(cluster: str):
    """
    Consulta BigQuery para obtener la suma del monto autorizado por hora para un cluster dado.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas 'hora' y 'monto_total'.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT
            CAST(SUBSTR(Hora_Host_Salida_Autoriz, 1, 2) AS INT64) AS hora,
            SUM({columna_monto}) AS monto_total
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE cluster = {cluster_int}
        GROUP BY hora
        ORDER BY hora
    """

    return client.query(query).to_dataframe()


# Fig 14
def cargar_distribucion_porcentaje_transacciones_hora():
    """
    Devuelve la distribución porcentual de transacciones por hora y cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas: hora, CLUSTER, transacciones.
    """
    client = bigquery.Client(project="ai-insights-hub")

    query = """
        SELECT
          CAST(SUBSTR(Hora_Host_Salida_Autoriz, 1, 2) AS INT64) AS hora,
          CLUSTER,
          COUNT(*) AS transacciones
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE CAST(SUBSTR(Hora_Host_Salida_Autoriz, 1, 2) AS INT64) >= 0
        GROUP BY hora, CLUSTER
        ORDER BY hora, CLUSTER
    """

    return client.query(query).to_dataframe()


# Fig 15
def cargar_distribucion_porcentaje_montos_hora():
    """
    Devuelve la distribución de montos sumados por hora y cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas: hora, CLUSTER, monto_total.
    """
    client = bigquery.Client(project="ai-insights-hub")

    query = """
        SELECT
          CAST(SUBSTR(Hora_Host_Salida_Autoriz, 1, 2) AS INT64) AS hora,
          CLUSTER,
          SUM(Monto_Autoriz_Moneda_Orig) AS monto_total
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE CAST(SUBSTR(Hora_Host_Salida_Autoriz, 1, 2) AS INT64) >= 0
        GROUP BY hora, CLUSTER
        ORDER BY hora, CLUSTER
    """

    return client.query(query).to_dataframe()


# Fig 16 - No GCP


# Fig 17
def cargar_rechazos_por_codigo_interno(cluster: str):
    """
    Carga los datos de rechazos por código interno para un cluster específico.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas 'Nro_Rechazo_Interno' y 'Total_Rechazos'.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT 
            Nro_Rechazo_Interno,
            COUNT(*) AS Total_Rechazos
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE CLUSTER = {cluster_int}
        GROUP BY Nro_Rechazo_Interno
        ORDER BY Total_Rechazos DESC
    """

    return client.query(query).to_dataframe()


# Fig 18
def cargar_tasa_rechazo_por_codigo_interno(cluster: str):
    """
    Carga la tasa de rechazo (%) por código interno para un cluster específico.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas 'Nro_Rechazo_Interno' y 'Tasa_Rechazo_Cluster_Pct'.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        WITH total_cluster AS (
            SELECT COUNT(*) AS total_transacciones
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
        ),
        rechazos_por_codigo AS (
            SELECT 
                Nro_Rechazo_Interno,
                COUNT(*) AS cantidad_rechazos
            FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
            WHERE CLUSTER = {cluster_int}
            GROUP BY Nro_Rechazo_Interno
        )
        SELECT
            r.Nro_Rechazo_Interno,
            ROUND(r.cantidad_rechazos / t.total_transacciones * 100, 2) AS Tasa_Rechazo_Cluster_Pct
        FROM rechazos_por_codigo r
        CROSS JOIN total_cluster t
        ORDER BY Tasa_Rechazo_Cluster_Pct DESC
    """

    return client.query(query).to_dataframe()


# Fig 19
def cargar_montos_rechazados_por_codigo_interno(cluster: str):
    """
    Carga los montos rechazados (ARS) por código interno para un cluster específico.

    Args:
        cluster (str): Número del cluster.

    Returns:
        pd.DataFrame: DataFrame con columnas 'Nro_Rechazo_Interno' y 'Monto_ARS'.
    """
    client = bigquery.Client(project="ai-insights-hub")
    cluster_int = int(cluster)

    query = f"""
        SELECT 
            Nro_Rechazo_Interno,
            SUM(Monto_Autoriz_Moneda_Orig) AS Monto_ARS
        FROM `ai-insights-hub.teradata_transacciones_pru.transaccionesRechazadas_con_clusters_UNIFICADA_V2`
        WHERE CLUSTER = {cluster_int}
        GROUP BY Nro_Rechazo_Interno
        ORDER BY Monto_ARS DESC
    """

    return client.query(query).to_dataframe()
