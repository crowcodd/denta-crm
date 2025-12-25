import base64
import os

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SECRET_KEY = b"cc1025b3349209eca1b4a307ae6be3a4"


def encrypt_data(data: str) -> str:
    if data is None or data == "":
        return data

    # Генерируем случайный IV (16 байт)
    iv = os.urandom(16)

    # Создаем шифр
    cipher = Cipher(
        algorithms.AES(SECRET_KEY), modes.CBC(iv), backend=default_backend()
    )
    encryptor = cipher.encryptor()

    # Добавляем padding вручную (AES требует данные кратные 16 байтам)
    padded_data = data.encode()
    padding_length = 16 - (len(padded_data) % 16)
    padded_data += bytes([padding_length]) * padding_length

    # Шифруем
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    # Возвращаем IV + ciphertext в base64
    return base64.b64encode(iv + ciphertext).decode()


def decrypt_data(encrypted_data: str) -> str:
    if encrypted_data is None or encrypted_data == "":
        return encrypted_data

    # Декодируем из base64
    raw_data = base64.b64decode(encrypted_data)

    # Извлекаем IV (первые 16 байт)
    iv = raw_data[:16]
    ciphertext = raw_data[16:]

    # Создаем дешифратор
    cipher = Cipher(
        algorithms.AES(SECRET_KEY), modes.CBC(iv), backend=default_backend()
    )
    decryptor = cipher.decryptor()

    # Дешифруем
    decrypted_padded = decryptor.update(ciphertext) + decryptor.finalize()

    # Убираем padding (последний байт указывает длину padding)
    padding_length = decrypted_padded[-1]
    if padding_length > 16:
        raise ValueError("Invalid padding")

    return decrypted_padded[:-padding_length].decode()
