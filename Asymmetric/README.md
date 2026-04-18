# 🔐 Asymmetric Encryption (RSA Example)

## 📌 Overview

Asymmetric encryption uses **two keys**:

* Public Key → used to encrypt
* Private Key → used to decrypt

These keys are mathematically linked.

---

## ⚙️ How It Works

1. Generate key pair (public + private)
2. Share the public key
3. Encrypt message using public key
4. Decrypt using private key

---

## 💻 Example (Python - RSA)

```python
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Generate keys
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

# Message
message = b"Hello World"

# Encrypt using public key
encrypted = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Decrypt using private key
decrypted = private_key.decrypt(
    encrypted,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(decrypted.decode())
```

---

## 🔑 Key Points

* Uses 2 keys (public + private)
* Public key can be shared openly
* Private key must be kept secret
* More secure for communication setup

---

## ⚡ Use Cases

* Secure communication (HTTPS)
* Digital signatures
* Key exchange

---

## 🎯 Summary

> Asymmetric Encryption = Public key locks, Private key unlocks
