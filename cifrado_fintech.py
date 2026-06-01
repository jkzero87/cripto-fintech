"""
FinTech Solutions - Módulo de cifrado de datos financieros sensibles.
AES-256-GCM (cifrado autenticado) + PBKDF2-HMAC-SHA256 para derivar la clave.
"""

import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def derivar_clave(password: str, salt: bytes) -> bytes:
    """Convierte una contraseña en una clave AES-256 (32 bytes)."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,                 # 256 bits -> AES-256
        salt=salt,
        iterations=600_000,        # lento a propósito: resiste fuerza bruta
    )
    return kdf.derive(password.encode())


def cifrar(texto_plano: str, password: str) -> str:
    """Cifra un dato. Devuelve base64 de: salt(16) + nonce(12) + ciphertext+tag."""
    salt = os.urandom(16)          # salt único por dato (público, no secreto)
    nonce = os.urandom(12)         # nonce de 96 bits, nunca se reutiliza
    clave = derivar_clave(password, salt)

    aesgcm = AESGCM(clave)
    ciphertext = aesgcm.encrypt(nonce, texto_plano.encode(), None)

    paquete = salt + nonce + ciphertext
    return base64.b64encode(paquete).decode()


def descifrar(dato_cifrado: str, password: str) -> str:
    """Descifra y verifica integridad. Si fue manipulado, lanza InvalidTag."""
    paquete = base64.b64decode(dato_cifrado)
    salt, nonce, ciphertext = paquete[:16], paquete[16:28], paquete[28:]

    clave = derivar_clave(password, salt)
    aesgcm = AESGCM(clave)
    texto_plano = aesgcm.decrypt(nonce, ciphertext, None)
    return texto_plano.decode()