import random
import string 

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

#methethod to shuffle the key randomly 
random.shuffle(key)


#print(f"Chars: {chars}" )
#print(f"Key: {key}")

#Encryption
plain_text = input("Enter the text to encrypt: ")
cipher = ""

for letters in plain_text:
	index = chars. index(letters)
	cipher += key[index]
	
print(f"Plain text: {plain_text}")
print(f"Cipher text: {cipher}")



#Decryption
cipher = input("Enter the text to decrypt: ")
plain_text = ""

for letter in cipher:
	index = key.index(letter)
	plain_text += chars[index]

print(f"Cipher text: {cipher}")	
print(f"Plain text: {plain_text}")