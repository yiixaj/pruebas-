import pandas as pd
import os
from django.conf import settings

class CSVLoader:
    _dataframe = None
    _dataexcel = None

    nombres_clusters = {
        '2': 'Rechazos por Problemas Técnicos o del Sistema-EPS.',
        '4': 'Rechazos por fondos insuficientes-MARCA.',
        '9': 'Rechazos por Tarjeta Restringida-EPS.',
        '10': 'Rechazos por sincronización de clave PIN-EPS',
        '11': 'Rechazos por comercio inválido-EPS.'
    }
    colores_clusters = {
        '2': '#f5ee66',
        '4': 'dca6f2',
        '9': 'f5b14e',
        '10': '#2e7f65',
        '11': '#80ec63'
    }

    Cod_Respuesta_Autorizacion = {
        "100": "Denegado, no honrar",
        "101": "Denegado, tarjeta expirada",
        "102": "Denegado, sospecha de fraude",
        "103": "Denegado, el comercio debe contactar al adquirente",
        "104": "Denegado, tarjeta restringida",
        "105": "Denegado, el comercio debe llamar al departamento de seguridad del adquirente",
        "106": "Denegado, el comercio debe llamar al departamento de seguridad del adquirente",
        "107": "Denegado, el comercio debe llamar al departamento de seguridad del adquirente",
        "109": "Denegado, comercio inválido",
        "110": "Denegado, monto inválido",
        "111": "Denegado, número de tarjeta inválido",
        "114": "Denegado, no existe cuenta del tipo solicitado",
        "115": "Denegado, función solicitada no soportada",
        "116": "Denegado, fondos insuficientes",
        "117": "Denegado, PIN incorrecto",
        "118": "Denegado, no hay registro de la tarjeta",
        "119": "Denegado, transacción no permitida al tarjetahabiente",
        "120": "Denegado, transacción no permitida al terminal",
        "121": "Denegado, excede el límite de retiro",
        "122": "Denegado, violación de seguridad",
        "124": "Denegado, violación de la ley",
        "126": "Denegado, bloque de PIN inválido",
        "128": "Denegado, error de sincronización de clave PIN",
        "129": "Denegado, sospecha de tarjeta falsificada",
        "141": "Excede monto máximo para cash-back",
        "143": "Comercio no opera con cash-back",
        "144": "Control full banda en el comercio: No se permite ingreso manual",
        "153": "Cuenta inválida, expirada",
        "180": "Denegado, monto no encontrado",
        "182": "Denegado, nuevo PIN inválido",
        "187": "Denegado, cuenta de cliente/proveedor no válida",
        "189": "Denegado, proveedor no efectivo",
        "190": "Denegado, datos del proveedor no válidos",
        "192": "Denegado, información personal no encontrada",
        "198": "Error de sincronizacion de llaves en primer intento",
        "202": "Retener tarjeta, sospecha de fraude",
        "204": "Retener tarjeta, tarjeta restringida",
        "208": "Retener tarjeta, tarjeta perdida",
        "209": "Retener tarjeta, tarjeta robada",
        "400": "Anulación aceptada",
        "481": "Anulación, transacción original no encontrada",
        "484": "Anulación, transacción original no aprobada",
        "500": "Conciliado, en saldo",
        "502": "Importe no conciliado, totales proporcionados",
        "687": "Error de formato, sin catalogar, profundizar",
        "900": "Solicitud en curso",
        "902": "Transacción no válida",
        "903": "Vuelva a introducir la transacción",
        "904": "Error de formato",
        "905": "Adquirente no admitido por el conmutador",
        "908": "No se puede encontrar el destino de la transacción para el enrutamiento",
        "909": "Mal funcionamiento del sistema",
        "912": "Emisor de tarjeta no disponible",
        "913": "Transmisión duplicada",
        "915": "Error de corte de reconciliación o de punto de control",
        "940": "Error de base de datos"
    }

    @classmethod
    def get_dataframe(cls):
        if cls._dataframe is None:
            ruta = os.path.join(settings.BASE_DIR, 'data', 'clusters.csv')
            df = pd.read_csv(ruta, header=0, sep=",")

            columna_monto = "Monto_Autoriz_Moneda_Orig"

            df["Hora_Host_Salida_Autoriz"] = df["Hora_Host_Salida_Autoriz"].astype(str)
            df["hora"] = df["Hora_Host_Salida_Autoriz"].str.slice(0, 2)

            for col in df.columns:
                if col != columna_monto:
                    df[col] = df[col].astype(str)

            df["Hora_Host_Salida_Autoriz"] = pd.to_datetime(df["Hora_Host_Salida_Autoriz"], format="%H:%M:%S", errors="coerce")
            df["hora"] = pd.to_numeric(df["hora"], errors="coerce").fillna(-1).astype(int)
            
            df["CLUSTER"] = df["CLUSTER"].astype(str)
            df["nombre_cluster"] = df["CLUSTER"].map(cls.nombres_clusters)
            df["colores_clusters"] = df["CLUSTER"].map(cls.colores_clusters)

            cls._dataframe = df
        return cls._dataframe
    
    @classmethod
    def get_dataexcel(cls):
        if cls._dataframe is None:
            ruta = os.path.join(settings.BASE_DIR, 'data', 'clusters.xlsx')
            df = pd.read_excel(ruta, engine="openpyxl")
            cls._dataexcel = df
        return cls._dataexcel