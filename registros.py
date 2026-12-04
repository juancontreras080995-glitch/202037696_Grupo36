"""Tarea 3. Configuración del analizador SDM630."""

REGISTROS = {
    "0x00": {
        "magnitud": "Tensión", "fase": "L1", "formato": "Float32",
        "umbral": 250.0, "unidad": "V",
    },
    "0x06": {
        "magnitud": "Corriente", "fase": "L1", "formato": "Float32",
        "umbral": 100.0, "unidad": "A",
    },
    "0x46": {
        "magnitud": "Frecuencia", "fase": "Sistema", "formato": "Float32",
        "umbral": 52.0, "unidad": "Hz",
    },
}


def evaluar_registro(codigo, valor):
    dato = REGISTROS[codigo]
    estado = "Alarma" if valor > dato["umbral"] else "Normal"
    return f"{dato['magnitud']} {valor} {dato['unidad']} | {estado}"
