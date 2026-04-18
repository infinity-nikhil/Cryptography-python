from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

#256 bit key generation 
key = AESGCM.generate_key(bit_length=256)
#print("And the key is:", key)
aesgcm = AESGCM(key) #Again telling ki we are going to use it in encryption
#print("and the aesgcm key is: ", aesgcm)

# Random nonce (Important for GCM)
nonce = os.urandom(12)

# Message
message = b"This is the encrypted messsage. And can't be tampered"

# Encryption 
ciphertext = aesgcm.encrypt(nonce, message, None)
print("Encrypted text: ", ciphertext)


#Decrypt
decryptedtext = aesgcm.decrypt(nonce, ciphertext, None)
print("Decrypted text: ", decryptedtext)
