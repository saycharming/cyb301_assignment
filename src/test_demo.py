from base64 import b64decode

from q1_rsa import generate_keys, encrypt_message as rsa_encrypt, decrypt_message as rsa_decrypt
from q2_aes import generate_key, encrypt_message as aes_encrypt, decrypt_message as aes_decrypt


def run_checks() -> None:
    rsa_public, rsa_private, _, _ = generate_keys(bits=16)
    rsa_message = "Hello CYB 301"
    rsa_cipher = rsa_encrypt(rsa_message, rsa_public)
    rsa_plain = rsa_decrypt(rsa_cipher, rsa_private)
    assert rsa_plain == rsa_message, "RSA decryption did not return the original message"

    aes_key = generate_key()
    aes_message = "AES works well"
    iv_b64, aes_cipher = aes_encrypt(aes_message, aes_key)
    aes_plain = aes_decrypt(iv_b64, aes_cipher, aes_key)
    assert aes_plain == aes_message, "AES decryption did not return the original message"
    assert len(b64decode(iv_b64)) == 16, "IV should be 16 bytes"

    print("All checks passed.")


if __name__ == "__main__":
    run_checks()
