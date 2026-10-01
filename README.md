# cripto-fintech

Cifrado de datos financieros sensibles (números de tarjeta, cuentas,
documentos de identidad) con **AES-256-GCM** y una clave derivada de una
contraseña con **PBKDF2-HMAC-SHA256**. Estudio de caso: FinTech Solutions.

## Cómo funciona

`cifrado_fintech.py` expone tres funciones:

- `derivar_clave(password, salt)`: PBKDF2-HMAC-SHA256 con 600 000 iteraciones
  produce una clave de 32 bytes (AES-256). Es lento a propósito, para que un
  ataque de fuerza bruta sobre la contraseña salga caro.
- `cifrar(texto, password)`: genera una sal de 16 bytes y un nonce de 12 bytes
  nuevos para cada dato, cifra con AES-GCM y devuelve en base64
  `sal + nonce + texto cifrado + etiqueta`.
- `descifrar(dato, password)`: separa las partes, deriva la misma clave y
  descifra. GCM es cifrado autenticado: si el dato fue alterado o la contraseña
  es incorrecta, lanza `InvalidTag` en lugar de devolver basura.

## Pruebas

`pruebas_fintech.py` recorre cuatro escenarios:

| Escenario | Qué comprueba |
|---|---|
| 1. Correctitud | Tres datos de ejemplo se cifran y se recuperan idénticos |
| 2. Manipulación | Alterar dos caracteres del dato cifrado hace fallar el descifrado |
| 3. Clave incorrecta | Descifrar con otra contraseña lanza `InvalidTag` |
| 4. Rendimiento | Tiempo de cifrar y descifrar 1000 transacciones |

El escenario 4 mide sobre todo PBKDF2: como cada dato lleva su propia sal, cada
operación deriva la clave desde cero (600 000 iteraciones). En una corrida de
prueba dio unas 11 operaciones por segundo en cada sentido. Es el costo de la
decisión de seguridad, no del AES.

## Uso

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python pruebas_fintech.py
```
