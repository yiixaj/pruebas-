from celery import shared_task
import re
import uuid
from datetime import datetime
import psycopg2

@shared_task
def load_ems_log(logfilename):
    """
    Parse EMSPERUS log and insert structured events into Postgres.
    """

    # Configurar conexión local a PostgreSQL
    conn = psycopg2.connect(
        dbname="smartincident",
        user="postgres",
        password="123",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()

    # Patrón para detectar inicio de evento
    event_pattern = re.compile(r"(\d{2}-\d{2}-\d{2});(\d{2}:\d{2}:\d{2}\.\d{3})\s+(\\[A-Z0-9\.\$]+)\s+([\w\.]+)\s+(\d+)")

    with open(logfilename, "r", encoding="utf-8") as f:
        current_event = {}
        events = []

        for line in f:
            line = line.strip()

            match = event_pattern.match(line)
            if match:
                # Si hay un evento previo, guardarlo
                if current_event:
                    events.append(current_event)

                # Extraer datos base del nuevo evento
                date_str, time_str, system_name, subsystem, event_number = match.groups()
                dt = datetime.strptime(f"20{date_str} {time_str}", "%Y-%m-%d %H:%M:%S.%f")

                current_event = {
                    "event_id": str(uuid.uuid4()),
                    "event_datetime": dt,
                    "system_name": system_name,
                    "subsystem": subsystem,
                    "event_number": int(event_number),
                    "message_summary": "",
                }
            else:
                # Acumular las líneas de mensaje
                if "message_summary" in current_event:
                    current_event["message_summary"] += " " + line

        # Guardar el último evento
        if current_event:
            events.append(current_event)

    # Insertar en la base
    for e in events:
        cur.execute("""
            INSERT INTO eps_logs.event_log
            (event_id, event_datetime, system_name, subsystem, event_number, message_summary)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            e["event_id"], e["event_datetime"], e["system_name"], e["subsystem"], e["event_number"], e["message_summary"]
        ))

    conn.commit()
    cur.close()
    conn.close()

    print(f"✅ {len(events)} eventos cargados desde {logfilename}")
