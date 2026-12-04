"""Tarea 2. Control simulado de caudal en L/min."""


def ajustar_caudal(caudal):
    if caudal > 25:
        return caudal, "Descartar lote"
    if caudal < 12:
        return round(caudal + 1.5, 1), "Abrir válvula"
    if caudal <= 18:
        return round(caudal + 0.1, 1), "Zona óptima"
    return round(caudal - 2.0, 1), "Cerrar parcialmente"
