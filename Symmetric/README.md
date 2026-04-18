# 🔐 Symmetric Encryption (Fernet Example)

## 📌 Overview

Symmetric encryption is a method where the **same secret key** is used to:

* Encrypt data
* Decrypt data

If someone has the key, they can both lock and unlock the data.

---

## ⚙️ How It Works

1. Generate a secret key
2. Use the key to encrypt the message
3. Use the same key to decrypt the message

---

## 💻 Example (Python - Fernet)

```python
from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()
cipher = Fernet(key)

# Message
message = b"Hello World"

# Encrypt
encrypted = cipher.encrypt(message)

# Decrypt
decrypted = cipher.decrypt(encrypted)

print(decrypted.decode())
```

---

## 🔑 Key Points

* Same key is used for encryption and decryption
* Fast and efficient
* Used in real-world apps like messaging systems

---

## ⚠️ Limitation

* Key sharing is a challenge
  (How do you securely share the key?)

---

## 🎯 Summary

> Symmetric Encryption = One key to lock and unlock data
