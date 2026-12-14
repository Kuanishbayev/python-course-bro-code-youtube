# encryption program

import random
import string

# print(string.punctuation)
# print(string.digits)
# print(string.ascii_letters)
# print(string.whitespace)
# print(len(string.whitespace))

chars = " " + string.punctuation + string.digits + string.ascii_letters

chars = list(chars)

key = chars.copy()

random.shuffle(key)

# print(chars)
# print(key)

# ENCRYPT

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    cipher_text += key[chars.index(letter)]

print(f"Original message: {plain_text}")
print(f"Encrypted message: {cipher_text}")


# DECRYPT

cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    plain_text += chars[key.index(letter)]

print(f"Cipher message: {cipher_text}")
print(f"Decrypted message: {plain_text}")