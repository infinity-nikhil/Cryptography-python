#Imports that we are going to use 
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Key pair generation 
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

#Public Key derivation from private key
public_key = private_key.public_key()

#message 
message =  b"This is an encrypted message"

#Encryption
encrypted_msg = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Encrypted message is: ", encrypted_msg)

#Decryption 
decrypted_msg = private_key.decrypt(
    encrypted_msg,
        padding.OAEP(   #This padding block prevents same encryption of same msg
        mgf=padding.MGF1(algorithm=hashes.SHA256()), # By hasing and masking
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("The decrypted message is: ",decrypted_msg)