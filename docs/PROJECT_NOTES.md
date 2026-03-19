# Project Notes

This submission was prepared to match the two questions in the CYB 301 tutor-marked assessment.

## Question 1 summary

The RSA section was written from scratch using core Python features.
Instead of using a ready-made RSA package, the logic was implemented directly so the steps are visible:

- prime number generation
- primality testing with Miller-Rabin
- public/private key generation
- encryption using modular exponentiation
- decryption using modular exponentiation

That approach makes it easier to explain how RSA works during presentation.

## Question 2 summary

The AES section uses the `cryptography` library because AES should not be hand-built for a normal class exercise unless the goal is to study the internal rounds in detail.

The program:
- accepts a plaintext message
- generates a random AES-128 key
- creates a random IV
- encrypts with CBC mode
- decrypts back to the original plaintext

The key, IV, and ciphertext are shown in base64 so the output stays readable.

## Testing done

A small script called `test_demo.py` was added to check both programs.
It verifies that:
- RSA decryption returns the original message
- AES decryption returns the original message
- the AES IV is the correct size

## Final note

Before submission, add the group members' names and matric numbers anywhere your lecturer expects them. The code is ready, but that admin detail can still ruin a smooth submission if it is ignored.
