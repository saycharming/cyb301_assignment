# CYB 301 Lab Exercise Solution

This package contains complete solutions for the two tasks in the CYB 301 lab exercise:

1. RSA encryption and decryption in Python
2. AES-128 CBC encryption and decryption in Python

## Folder structure

- `src/q1_rsa.py` - RSA program
- `src/q2_aes.py` - AES program
- `src/test_demo.py` - a small script that checks both programs
- `docs/BEGINNER_GUIDE.md` - simple walkthrough for someone still learning
- `docs/PROJECT_NOTES.md` - summary of what was built and the decisions made
- `output/` - saved sample outputs from test runs
- `requirements.txt` - Python dependency for the AES part

## How to run

### 1. Install Python
Make sure Python 3 is installed on your computer.

### 2. Install the required package
Open your terminal in this project folder and run:

```bash
pip install -r requirements.txt
```

### 3. Run Question 1 (RSA)
```bash
python src/q1_rsa.py
```

### 4. Run Question 2 (AES)
```bash
python src/q2_aes.py
```

### 5. Run the simple checks
```bash
python src/test_demo.py
```

## What each program does

### RSA program
- generates two random prime numbers
- builds the public and private keys
- encrypts the message entered by the user
- decrypts the encrypted message back to normal text
- uses Miller-Rabin probabilistic primality testing for prime generation

### AES program
- accepts a message from the user
- generates a random AES-128 key
- encrypts the message using CBC mode
- decrypts the ciphertext back to the original message
- shows the IV, key, ciphertext, and decrypted result

## Submission note
This lab guideline says the work is a group submission and the final file should include all group members' full names and matric numbers. Update that before sending it in.
