import math
import random
from typing import Tuple, List


def is_probable_prime(n: int, rounds: int = 8) -> bool:
    """Use the Miller-Rabin primality test.

    This is not a proof, but it is strong enough for a simple lab project.
    """
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for prime in small_primes:
        if n == prime:
            return True
        if n % prime == 0:
            return False

    # Write n - 1 as d * 2^s
    s = 0
    d = n - 1
    while d % 2 == 0:
        s += 1
        d //= 2

    for _ in range(rounds):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits: int = 16) -> int:
    """Generate a random odd prime number with the requested bit length."""
    while True:
        candidate = random.getrandbits(bits)
        candidate |= (1 << bits - 1) | 1
        if is_probable_prime(candidate):
            return candidate


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inverse(a: int, m: int) -> int:
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError("Modular inverse does not exist.")
    return x % m


def generate_keys(bits: int = 16) -> Tuple[Tuple[int, int], Tuple[int, int], int, int]:
    p = generate_prime(bits)
    q = generate_prime(bits)
    while q == p:
        q = generate_prime(bits)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2

    d = mod_inverse(e, phi)
    return (n, e), (n, d), p, q


def encrypt_message(message: str, public_key: Tuple[int, int]) -> List[int]:
    n, e = public_key
    return [pow(ord(char), e, n) for char in message]


def decrypt_message(ciphertext: List[int], private_key: Tuple[int, int]) -> str:
    n, d = private_key
    return ''.join(chr(pow(piece, d, n)) for piece in ciphertext)


def main() -> None:
    print("RSA Encryption and Decryption Demo")
    print("-" * 40)
    message = input("Enter a message to encrypt: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    public_key, private_key, p, q = generate_keys(bits=16)
    ciphertext = encrypt_message(message, public_key)
    decrypted_message = decrypt_message(ciphertext, private_key)

    print(f"Prime p: {p}")
    print(f"Prime q: {q}")
    print(f"Public Key (n, e): {public_key}")
    print(f"Private Key (n, d): {private_key}")
    print(f"Ciphertext: {ciphertext}")
    print(f"Decrypted Message: {decrypted_message}")


if __name__ == "__main__":
    main()
