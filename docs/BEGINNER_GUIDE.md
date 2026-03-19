# Beginner Guide

## What this assignment is about

This lab is really about learning the basic idea behind two kinds of encryption.

- **RSA** is an example of asymmetric encryption. It uses two keys.
  - One key is public, so it can be shared.
  - The other key is private, so it must be kept safe.
- **AES** is an example of symmetric encryption. It uses one secret key for both encryption and decryption.

So in plain English: one side uses two keys, the other side uses one shared key.

## What we built

We created two separate Python programs.

### 1. RSA program
This file is `q1_rsa.py`.

It does the following:
- generates two prime numbers
- multiplies them to get `n`
- calculates Euler's totient
- chooses a public exponent `e`
- calculates the private exponent `d`
- encrypts each character of the message
- decrypts the ciphertext back into readable text

We used the **Miller-Rabin** test to check whether a generated number is probably prime. That matters because RSA depends heavily on prime numbers.

### 2. AES program
This file is `q2_aes.py`.

It does the following:
- asks the user for a message
- creates a random 128-bit AES key
- creates a random IV
- pads the message so it matches AES block requirements
- encrypts the message in CBC mode
- decrypts it back to the original message

The AES program uses the `cryptography` library because it handles the hard low-level parts properly.

## Why the code was arranged this way

The code was split into functions so each part has one clear job.

For example:
- prime generation is in its own function
- key generation is in its own function
- encryption and decryption are separate

That makes the program easier to read, test, and explain during presentation.

## A few things beginners should notice

### `pow(base, exponent, modulus)`
Python has a built-in shortcut for modular exponentiation. That is a big deal in cryptography because it is faster and cleaner than doing huge power calculations manually.

### Padding in AES
AES works with fixed-size blocks. Real messages are not always the perfect length, so padding is added before encryption and removed after decryption.

### Random values matter
For encryption, predictable values are bad news. That is why the AES key and IV are generated randomly. The RSA primes are also generated randomly.

## What we achieved in this solution

- completed both questions in separate Python files
- used proper RSA key generation logic for a lab-level project
- used probabilistic primality testing instead of naive prime checking
- used AES-128 in CBC mode exactly as requested
- included a simple test script to confirm both programs work
- saved sample outputs to make the results easy to show
- wrote the files in a way that is easier for a beginner to follow

## Small honesty note

This project is correct for a school lab, but it is still a teaching version.
Real production cryptography systems usually have more safeguards, larger key sizes, better message handling, and stricter security rules. So this is solid for learning, but not the kind of thing you would throw straight into a banking app and pray over.
