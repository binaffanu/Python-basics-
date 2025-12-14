import random
import string

chars = " "+ string.punctuation + string.digits + string.ascii_letters

chars = list(chars)
key = chars.copy()

random.shuffle(key)

pt = input("Enter the plain text: ")
cipher = ""

for letters in pt:
	index = chars.index(letters)
	cipher += key[index]

print(f"Plain text is {pt}")
print(f"Cipher text: {cipher}")

#Decryption
cipher = input("Enter the cipher text: ")
pt = ""

for letters in cipher:
	index = key.index(letters)
	pt += chars[index]


print(f"Cipher text: {cipher}")
print(f"Plain text is {pt}")
