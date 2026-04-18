#Now lets cross check this thing if we have the key and token are we able to decode it 
from cryptography.fernet import Fernet

#we just took printed the key and the encrypted message on the terminal and here we are testing it
key = "get it ptinted from the terminal of fernet_example.py";

#Using this shi.. for enryption and decryption
secret = Fernet(key)

token = b'Again print the encrypted message on terminal from main file and print it here'

decoded = secret.decrypt(token);

print(decoded);