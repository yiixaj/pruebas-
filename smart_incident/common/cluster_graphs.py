import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from common.data_loader import (
    cargar_dataframe_filtrado,
    cargar_dataframe_completo,
    cargar_dataframe_cluster,
    cargar_top_establecimientos,
    cargar_muestra_cluster,
    cargar_top_terminales,
    cargar_top_rubros,
    cargar_top_instrumentos,
    cargar_top_codigos_respuesta,
    cargar_transacciones_por_cluster,
    cargar_montos_por_cluster,
    cargar_distribucion_monto_cluster,
    cargar_distribucion_horaria_cluster,
    cargar_top10_combinaciones_intentos,
    cargar_top5_metodos_ingreso,
    cargar_montos_por_hora,
    cargar_distribucion_porcentaje_transacciones_hora,
    cargar_distribucion_porcentaje_montos_hora,
    cargar_rechazos_por_codigo_interno,
    cargar_tasa_rechazo_por_codigo_interno,
    cargar_montos_rechazados_por_codigo_interno,
)
from common.csv_loader import CSVLoader

# Nombre de la columna de montos a graficar
columna_monto = "Monto_Autoriz_Moneda_Orig"
colores = px.colors.qualitative.Plotly
instrument_type_desc = {
    "VD": "Visa Debit",
    "V6": "Visa Crédito Ardef",
    "MK": "Mastercard Prepago",
    "MC": "Mastercard Classic",
    "MD": "Mastercard Debit",
    "PB": "Marca Privada",
    "SR": "Store Value (Reloadable)",
    "VC": "Visa Classic",
    "VN": "Visa Naranja",
    "MS": "Maestro",
    "PN": "Marca Privada Naranja Pura",
}


def generar_fig1(cluster: str):
    """
    Genera el gráfico boxplot (fig1) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '1')

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_muestra_cluster(cluster)

    if df.empty:
        raise ValueError(f"No hay datos para el cluster {cluster}")

    nombre_legible = f"Cluster {cluster}"

    fig = px.box(
        df,
        x="CLUSTER",
        y=columna_monto,
        color="CLUSTER",
        points=False,
        color_discrete_map=CSVLoader.colores_clusters,
        labels={columna_monto: "Monto Autorizado", "CLUSTER": "Cluster"},
        title=f"Distribución de montos autorizados – {nombre_legible}",
    )

    return fig


def generar_fig2(cluster: str):
    """
    Genera el gráfico fig2 (Top 6 establecimientos por porcentaje) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '2', '4', etc.)

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_top_establecimientos(cluster)

    fig = px.bar(
        df,
        x="Establecimiento",
        y="Porcentaje",
        color_discrete_sequence=[colores[1]],
        labels={"Porcentaje": "Porcentaje (%)"},
        title="Top 6 establecimientos (porcentaje respecto al total)",
        hover_data={"Frecuencia": True, "Porcentaje": ":.2f"},
    )
    fig.update_layout(yaxis_tickformat=".2f")

    return fig


def generar_fig3(cluster: str):
    """
    Genera el gráfico fig3 (Top 5 terminales por porcentaje) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '2', '4', etc.)

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_top_terminales(cluster)

    fig = px.bar(
        df,
        x="Terminal",
        y="Porcentaje",
        color_discrete_sequence=[colores[2]],
        labels={"Porcentaje": "Porcentaje (%)"},
        title="Top 5 terminales (porcentaje respecto al total)",
        hover_data={"Frecuencia": True, "Porcentaje": ":.2f"},
    )
    fig.update_layout(yaxis_tickformat=".2f")

    return fig


def generar_fig4(cluster: str):
    """
    Genera el gráfico fig4 (Top 5 rubros por porcentaje) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '2', '4', etc.)

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_top_rubros(cluster)

    fig = px.bar(
        df,
        x="Rubro",
        y="Porcentaje",
        color_discrete_sequence=[colores[3]],
        labels={"Porcentaje": "Porcentaje (%)"},
        title="Top 5 rubros (porcentaje respecto al total)",
        hover_data={"Frecuencia": True, "Porcentaje": ":.2f"},
    )
    fig.update_layout(yaxis_tickformat=".2f")

    return fig


def generar_fig5(cluster: str):
    """
    Genera el gráfico fig5 (Top 5 tipos de instrumento por porcentaje) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '2', '4', etc.)

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_top_instrumentos(cluster)

    # Mapear descripción desde diccionario
    df["Descripcion"] = df["Codigo"].map(instrument_type_desc)

    # Limpiar y manejar valores nulos
    df = df.replace([float("inf"), float("-inf")], np.nan)
    df = df.dropna(subset=["Descripcion", "Porcentaje"])

    fig = px.bar(
        df,
        x="Descripcion",
        y="Porcentaje",
        color_discrete_sequence=[colores[4]],
        labels={"Porcentaje": "Porcentaje (%)", "Descripcion": "Descripción"},
        title="Top 5 tipos de instrumento (porcentaje respecto al total)",
        hover_data={"Frecuencia": True, "Porcentaje": ":.2f"},
    )
    fig.update_layout(yaxis_tickformat=".2f")

    return fig


def generar_fig6(cluster: str):
    """
    Genera el gráfico fig6 (Top 8 códigos de respuesta por porcentaje) para el cluster solicitado.

    Args:
        cluster (str): Número de cluster (ej. '2', '4', etc.)

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_top_codigos_respuesta(cluster)

    # Mapear descripción desde diccionario (si existe)
    df["Descripcion"] = df["Codigo"].map(CSVLoader.Cod_Respuesta_Autorizacion)

    # Limpieza
    df = df.replace([float("inf"), float("-inf")], np.nan)
    df = df.dropna(subset=["Descripcion", "Porcentaje"])

    fig = px.bar(
        df,
        x="Codigo",
        y="Porcentaje",
        color_discrete_sequence=[px.colors.qualitative.Plotly[8]],
        labels={"Porcentaje": "Porcentaje (%)", "Codigo": "Código"},
        title="Top 8 códigos de respuesta (porcentaje respecto al total)",
        hover_data={"Descripcion": True, "Frecuencia": True, "Porcentaje": ":.2f"},
    )

    fig.update_layout(yaxis_tickformat=".2f", xaxis_tickangle=-30, margin={"b": 100})

    return fig


def generar_fig7(umbral: int):
    """
    Genera el gráfico fig7: número de transacciones por cluster, destacando los que superan el umbral.

    Args:
        umbral (int): Umbral de transacciones para marcar visualmente.

    Returns:
        plotly.graph_objects.Figure: Gráfico generado.
    """
    df = cargar_transacciones_por_cluster()

    # Colorear según umbral
    colores_barras = [
        "red" if val > umbral else "blue" for val in df["NumeroTransacciones"]
    ]

    # Crear gráfico
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=df["Cluster"],
            y=df["NumeroTransacciones"],
            marker_color=colores_barras,
            name="Transacciones",
        )
    )

    # Agregar línea de umbral
    fig.add_trace(
        go.Scatter(
            x=df["Cluster"],
            y=[umbral] * len(df),
            mode="lines",
            line=dict(color="orange", dash="dash"),
            name=f"Umbral ({umbral})",
        )
    )

    fig.update_layout(
        title="Número de transacciones por cluster",
        xaxis_title="Cluster",
        yaxis_title="Nº de transacciones",
    )

    return fig


def generar_fig8():
    """
    Genera el gráfico fig8: Monto total autorizado por cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_montos_por_cluster()

    fig = px.bar(
        df,
        x="Cluster",
        y="MontoTotal",
        color="Cluster",
        color_discrete_sequence=colores,
        labels={"MontoTotal": "Monto total autorizado", "Cluster": "Cluster"},
        title="Monto total autorizado por cluster",
    )

    return fig


def generar_fig9():
    """
    Genera el gráfico fig9: Distribución del monto autorizado por cluster (boxplot completo).
    """
    df = cargar_distribucion_monto_cluster()

    fig = px.box(
        df,
        x="CLUSTER",
        y="Monto_Autorizado",
        color="CLUSTER",
        color_discrete_sequence=px.colors.qualitative.Plotly,
        title="Distribución del monto autorizado por cluster",
        points=False,
        labels={"CLUSTER": "Cluster", "Monto_Autorizado": "Monto autorizado"},
    )

    return fig


def generar_fig10(cluster: str):
    """
    Genera el gráfico fig10: Distribución horaria de transacciones por cluster.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_distribucion_horaria_cluster(cluster)

    df["hora_formateada"] = df["hora"].apply(lambda h: f"{int(h):02d}:00")

    fig = px.line(
        df,
        x="hora_formateada",
        y="transacciones",
        markers=True,
        labels={"hora_formateada": "Hora del día", "transacciones": "Cantidad"},
        title="Distribución horaria de transacciones",
        color_discrete_sequence=[colores[6]],
    )

    return fig


def generar_fig11(cluster: str):
    """
    Genera el gráfico fig11: Top 10 combinaciones con más intentos de transacción por cluster.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_top10_combinaciones_intentos(cluster)

    # Formatear descripción de tarjeta (mostrar primeros 4 y últimos 4 dígitos)
    def format_tarjeta(tarjeta):
        if isinstance(tarjeta, str) and len(tarjeta) >= 8:
            return f"Tarjeta: {tarjeta[:4]} **** **** {tarjeta[-4:]}"
        return f"Tarjeta: {tarjeta}"

    df["descripcion"] = df["Nro_Tarjeta"].apply(format_tarjeta)

    fig = px.bar(
        df,
        x="descripcion",
        y="intentos",
        text="intentos",
        labels={"intentos": "Nº de intentos", "descripcion": "Descripción"},
        title=f"Top 10 combinaciones con más intentos - Cluster {cluster}",
        color_discrete_sequence=[colores[7]],
        hover_data={"hora_inicio": True, "hora_fin": True, "descripcion": False},
    )

    fig.update_layout(xaxis_tickangle=-45)

    return fig


def generar_fig12(cluster: str):
    """
    Genera el gráfico fig12: Top 5 métodos de ingreso de tarjeta por cluster.
    """
    metodo_map = {
        "1": "MANUAL",
        "2": "BANDA",
        "3": "COD BARRAS",
        "4": "OCR (OPTICAL)",
        "5": "CHIP",
        "6": "MANUAL AMEX",
        "7": "BANDA COMPLETA",
        "8": "ECOMMERCE",
        "9": "CONTACTLESS",
    }

    df = cargar_top5_metodos_ingreso(cluster)
    if df.empty:
        fig = px.bar(title="Top 5 métodos de ingreso (sin datos disponibles)")
        fig.update_layout(xaxis={"visible": False}, yaxis={"visible": False})
        return fig

    df["Metodo"] = df["Codigo"].map(metodo_map).fillna("DESCONOCIDO")

    fig = px.bar(
        df,
        x="Metodo",
        y="Porcentaje",
        color_discrete_sequence=[colores[5]],
        labels={"Porcentaje": "Porcentaje (%)", "Metodo": "Método"},
        title=f"Top 5 métodos de ingreso - Cluster {cluster}",
        hover_data={"Frecuencia": True, "Porcentaje": ":.2f"},
    )

    fig.update_layout(yaxis_tickformat=".2f")

    return fig


def generar_fig13(cluster: str):
    """
    Genera el gráfico fig13: Distribución horaria de montos por cluster.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_montos_por_hora(cluster)
    if df.empty:
        fig = px.line(
            title=f"Distribución horaria de montos - Cluster {cluster} (sin datos)"
        )
        return fig

    df["hora_formateada"] = df["hora"].apply(lambda h: f"{int(h):02d}:00")

    fig = px.line(
        df,
        x="hora_formateada",
        y="monto_total",
        markers=True,
        labels={
            "hora_formateada": "Hora del día",
            "monto_total": "Monto total autorizado",
        },
        title=f"Distribución horaria de montos - Cluster {cluster}",
        color_discrete_sequence=[colores[6]],
    )

    fig.update_traces(line=dict(color="forestgreen"))

    return fig


def generar_fig_area_trans():
    """
    Genera el gráfico de área: distribución porcentual de transacciones por hora por cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_distribucion_porcentaje_transacciones_hora()

    df["hora_str"] = df["hora"].apply(lambda h: f"{int(h):02d}:00")
    totales_hora = df.groupby("hora_str")["transacciones"].transform("sum")
    df["porcentaje"] = (df["transacciones"] / totales_hora) * 100

    fig = px.area(
        df,
        x="hora_str",
        y="porcentaje",
        color="CLUSTER",
        hover_data={"transacciones": True, "porcentaje": ":.2f"},
        labels={
            "hora_str": "Hora del día",
            "porcentaje": "Porcentaje (%)",
            "CLUSTER": "Cluster",
        },
        title="Distribución porcentual de transacciones por hora",
    )
    fig.update_layout(
        yaxis_tickformat=".0f",
        yaxis_title="Porcentaje (%)",
        legend_title="Cluster",
        hovermode="x unified",
    )
    return fig


def generar_fig_area_monto():
    """
    Genera el gráfico de área para distribución porcentual de montos por hora por cluster (fig_area_monto).

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    df = cargar_distribucion_porcentaje_montos_hora()

    df["hora_str"] = df["hora"].apply(lambda h: f"{int(h):02d}:00")
    totales_hora = df.groupby("hora_str")["monto_total"].transform("sum")
    df["porcentaje"] = (df["monto_total"] / totales_hora) * 100

    fig = px.area(
        df,
        x="hora_str",
        y="porcentaje",
        color="CLUSTER",
        custom_data=["monto_total"],
        labels={
            "hora_str": "Hora del día",
            "porcentaje": "% del monto autorizado",
            "CLUSTER": "Cluster",
        },
        title="Distribución porcentual de montos por hora (por cluster)",
        color_discrete_sequence=colores,
    )

    fig.update_traces(
        mode="none", hovertemplate="<b>%{x}</b><br>$%{customdata[0]:,.2f}<br>%{y:.2f}%"
    )

    fig.update_layout(yaxis_tickformat=".0f%%")

    return fig


def generar_fig_silhouette():
    """
    Genera el gráfico fig_sil: Evaluación de K con el índice Silhouette.

    Returns:
        plotly.graph_objects.Figure: gráfico generado
    """
    k_values = list(range(2, 79))
    silhouette_scores = [
        0.655709,
        0.428613,
        0.551549,
        0.642065,
        0.691647,
        0.717895,
        0.724359,
        0.776818,
        0.752370,
        0.752154,
        0.785338,
        0.817133,
        0.708372,
        0.754061,
        0.760053,
        0.750236,
        0.790109,
        0.800241,
        0.737850,
        0.736578,
        0.738730,
        0.799338,
        0.816516,
        0.819103,
        0.779704,
        0.792216,
        0.833620,
        0.822638,
        0.798039,
        0.801886,
        0.824396,
        0.827957,
        0.811770,
        0.839260,
        0.781556,
        0.826525,
        0.835970,
        0.868736,
        0.869204,
        0.860318,
        0.837308,
        0.848131,
        0.863338,
        0.857279,
        0.859339,
        0.864317,
        0.868286,
        0.827232,
        0.831194,
        0.842287,
        0.844202,
        0.876189,
        0.853649,
        0.886838,
        0.895334,
        0.891447,
        0.891918,
        0.894296,
        0.894478,
        0.894750,
        0.894104,
        0.877088,
        0.847605,
        0.848190,
        0.901120,
        0.885539,
        0.885847,
        0.860925,
        0.877217,
        0.872537,
        0.872767,
        0.870202,
        0.864677,
        0.888826,
        0.857912,
        0.894527,
        0.870415,
        0.862215,
    ]
    best_k = 66

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=k_values,
            y=silhouette_scores,
            mode="lines+markers",
            name="Silhouette Score",
            line=dict(color="blue"),
            marker=dict(color="blue"),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[best_k],
            y=[silhouette_scores[best_k - 2]],  # índice empieza en 0
            mode="markers",
            name="Mejor K",
            marker=dict(color="red", size=10, symbol="circle"),
        )
    )

    fig.update_layout(
        title="Evaluación de K con el índice Silhouette",
        xaxis_title="Número de Clusters (K)",
        yaxis_title="Valor del índice Silhouette",
    )

    return fig


def generar_fig17(cluster: str):
    """
    Genera el gráfico fig17: Rechazos por Código Interno.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_rechazos_por_codigo_interno(cluster)

    fig = px.bar(
        df,
        x="Nro_Rechazo_Interno",
        y="Total_Rechazos",
        title="Rechazos por Código Interno",
    )
    fig_json = fig.to_dict()
    fig_json = sanitize_json(fig_json)
    return fig_json


def generar_fig18(cluster: str):
    """
    Genera el gráfico fig18: Tasa de Rechazo (%) por Código Interno.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_tasa_rechazo_por_codigo_interno(cluster)

    fig = px.bar(
        df,
        x="Nro_Rechazo_Interno",
        y="Tasa_Rechazo_Cluster_Pct",
        title="Tasa de Rechazo (%) por Código Interno",
    )
    fig_json = fig.to_dict()
    fig_json = sanitize_json(fig_json)
    return fig_json


def generar_fig19(cluster: str):
    """
    Genera el gráfico fig19: Montos Rechazados (ARS) por Código Interno.

    Args:
        cluster (str): Número del cluster.

    Returns:
        plotly.graph_objects.Figure: gráfico generado.
    """
    df = cargar_montos_rechazados_por_codigo_interno(cluster)

    fig = px.bar(
        df,
        x="Nro_Rechazo_Interno",
        y="Monto_ARS",
        title="Montos Rechazados (ARS) por Código Interno",
    )
    fig_json = fig.to_dict()
    fig_json = sanitize_json(fig_json)
    return fig_json


def sanitize_json(obj):
    if isinstance(obj, float) and (pd.isna(obj) or np.isinf(obj)):
        return None
    elif isinstance(obj, (np.integer, np.floating)):
        return obj.item()
    elif isinstance(obj, np.ndarray):
        return sanitize_json(obj.tolist())
    elif isinstance(obj, list):
        return [sanitize_json(v) for v in obj]
    elif isinstance(obj, dict):
        return {k: sanitize_json(v) for k, v in obj.items()}
    else:
        return obj
