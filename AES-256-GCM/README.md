# 🔐 AES-256-GCM Encryption

## 📌 Overview

AES-256-GCM is a **modern symmetric encryption method** that provides:

* Confidentiality (encryption)
* Integrity (tamper detection)
* Authentication (data validation)

---

## 🧠 Breakdown

* **AES** → Encryption algorithm
* **256** → Key size (256-bit)
* **GCM** → Mode that adds authentication

---

## ⚙️ How It Works

1. Generate a 256-bit key
2. Generate a unique nonce
3. Encrypt data
4. Generate authentication tag
5. Verify and decrypt

---

## 💻 Example (Python)

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

# Generate key
key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)

# Generate nonce
nonce = os.urandom(12)

# Message
message = b"Hello World"

# Encrypt
ciphertext = aesgcm.encrypt(nonce, message, None)

# Decrypt
decrypted = aesgcm.decrypt(nonce, ciphertext, None)

print(decrypted.decode())
```

---

## 🔐 Important Concepts

### 🔑 Key

* Same key used for encryption & decryption

### 🎲 Nonce

* Random unique value for each encryption
* Must NEVER repeat

### 🧾 Authentication Tag

* Ensures data was not modified
* If tampered → decryption fails

---

## 🚨 Why GCM is Important

Without GCM:

* Data can be modified without detection ❌

With GCM:

* Any modification is detected instantly ✅

---

## ⚡ Use Cases

* HTTPS (secure websites)
* Messaging apps
* VPNs
* Cloud storage

---

## 🎯 Summary

> AES-256-GCM = Fast encryption + tamper detection + authentication
