# smart_incident/tasks.py
from celery import shared_task

@shared_task
def load_ems_log(filepath):
    print(f"📄 Cargando y organizando log desde: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            # Por ahora solo imprimimos para probar
            print(line.strip())
