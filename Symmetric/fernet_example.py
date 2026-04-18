from cryptography.fernet import Fernet
#Fernet is the package that allows us to generate key from mathematical operation

# Lets generate the key (only key)
key = Fernet.generate_key();
print("The secret key is:", key);

#Will tell that this key going to be used in encryption and decryption
secret = Fernet(key)

#encryption
message = secret.encrypt(b"This is a top scret message");
print("The encrypted message is:", message)

#decryption
decrypted = secret.decrypt(message)
print("The decrypted message is: ", decrypted)