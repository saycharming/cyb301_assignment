import os
from base64 import b64encode, b64decode

from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


BLOCK_SIZE_BITS = 128
KEY_SIZE_BYTES = 16  # AES-128


def generate_key() -> bytes:
    return os.urandom(KEY_SIZE_BYTES)


def encrypt_message(message: str, key: bytes) -> tuple[str, str]:
    iv = os.urandom(16)

    padder = padding.PKCS7(BLOCK_SIZE_BITS).padder()
    padded_data = padder.update(message.encode("utf-8")) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    return b64encode(iv).decode("utf-8"), b64encode(ciphertext).decode("utf-8")


def decrypt_message(iv_b64: str, ciphertext_b64: str, key: bytes) -> str:
    iv = b64decode(iv_b64)
    ciphertext = b64decode(ciphertext_b64)

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(BLOCK_SIZE_BITS).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
    return plaintext.decode("utf-8")


def main() -> None:
    print("AES-128 CBC Encryption and Decryption Demo")
    print("-" * 45)
    message = input("Enter a plaintext message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    key = generate_key()
    iv_b64, ciphertext_b64 = encrypt_message(message, key)
    decrypted_message = decrypt_message(iv_b64, ciphertext_b64, key)

    print(f"Original Message: {message}")
    print(f"AES Key (base64): {b64encode(key).decode('utf-8')}")
    print(f"IV (base64): {iv_b64}")
    print(f"Ciphertext (base64): {ciphertext_b64}")
    print(f"Decrypted Message: {decrypted_message}")


if __name__ == "__main__":
    main()
