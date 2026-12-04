"""Comprobación de los límites y las salidas del paso 2."""

from caudal import ajustar_caudal
from registros import REGISTROS, evaluar_registro

assert ajustar_caudal(10) == (11.5, "Abrir válvula")
assert ajustar_caudal(12) == (12.1, "Zona óptima")
assert ajustar_caudal(18) == (18.1, "Zona óptima")
assert ajustar_caudal(25) == (23, "Cerrar parcialmente")
assert ajustar_caudal(25.1) == (25.1, "Descartar lote")

for codigo, dato in REGISTROS.items():
    limite = dato["umbral"]
    assert evaluar_registro(codigo, limite).endswith("Normal")
    assert evaluar_registro(codigo, limite + 1).endswith("Alarma")

print("11 comprobaciones correctas.")
