# cripto-fintech

Implementación de AES-256-GCM con PBKDF2 para proteger datos financieros sensibles.
Estudio de caso: FinTech Solutions.

## Archivos
- `cifrado_fintech.py` — funciones de cifrado, descifrado y derivación de clave
- `pruebas_fintech.py` — validación en cuatro escenarios

## Uso
python3 -m venv venv
source venv/bin/activate
pip install cryptography
python pruebas_fintech.py
