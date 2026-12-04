"""Integración de control de caudal y supervisión eléctrica."""

from caudal import ajustar_caudal
from registros import evaluar_registro


def simular(caudal=10.0):
    valores = {"0x00": 230.0, "0x06": 101.0, "0x46": 50.0}
    for codigo, valor in valores.items():
        print(evaluar_registro(codigo, valor))

    for ciclo in range(1, 51):
        siguiente, accion = ajustar_caudal(caudal)
        print(f"Ciclo {ciclo} | {caudal:.1f} L/min | {accion}")
        if accion == "Descartar lote":
            break
        caudal = siguiente


if __name__ == "__main__":
    simular()
