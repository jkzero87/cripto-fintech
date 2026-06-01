"""Pruebas: correctitud, detección de manipulación, clave incorrecta y rendimiento."""

import time
from cryptography.exceptions import InvalidTag
from cifrado_fintech import cifrar, descifrar


def pruebas():
    password = "Cl4ve#Maestra$FinTech2024"

    # --- Escenario 1: cifrado/descifrado correcto ---
    datos = [
        "4111-1111-1111-1111",
        "Cuenta: 0123456789",
        "Juan Perez - CC 1098765432",
    ]
    print("=== Escenario 1: Correctitud ===")
    for d in datos:
        c = cifrar(d, password)
        r = descifrar(c, password)
        assert r == d
        print(f"OK | {d[:12]}... -> cifrado -> recuperado correctamente")

    # --- Escenario 2: deteccion de manipulacion ---
    print("\n=== Escenario 2: Deteccion de manipulacion ===")
    cifrado = cifrar("Saldo: 5000000", password)
    alterado = cifrado[:-2] + ("AB" if cifrado[-2:] != "AB" else "CD")
    try:
        descifrar(alterado, password)
        print("FALLO: no detecto la manipulacion")
    except Exception:
        print("OK | Manipulacion detectada y descifrado abortado")

    # --- Escenario 3: clave incorrecta ---
    print("\n=== Escenario 3: Clave incorrecta ===")
    cifrado = cifrar("dato secreto", password)
    try:
        descifrar(cifrado, "clave_incorrecta")
        print("FALLO: descifro con clave erronea")
    except InvalidTag:
        print("OK | Clave incorrecta rechazada")

    # --- Escenario 4: rendimiento ---
    print("\n=== Escenario 4: Rendimiento (1000 transacciones) ===")
    muestra = "4111-1111-1111-1111"
    n = 1000

    t0 = time.perf_counter()
    cifrados = [cifrar(muestra, password) for _ in range(n)]
    t_cifrado = time.perf_counter() - t0

    t0 = time.perf_counter()
    for c in cifrados:
        descifrar(c, password)
    t_descifrado = time.perf_counter() - t0

    print(f"Cifrado:    {t_cifrado:.3f}s ({n/t_cifrado:,.0f} ops/s)")
    print(f"Descifrado: {t_descifrado:.3f}s ({n/t_descifrado:,.0f} ops/s)")


if __name__ == "__main__":
    pruebas()