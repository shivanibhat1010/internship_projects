from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Key generation
key = RSA.generate(2048)
private_key = key.export_key()
public_key = key.publickey().export_key()

# Save keys (optional)
with open("private.pem", "wb") as f:
    f.write(private_key)
with open("public.pem", "wb") as f:
    f.write(public_key)

# Encrypt
recipient_key = RSA.import_key(public_key)
cipher_rsa = PKCS1_OAEP.new(recipient_key)
ciphertext = cipher_rsa.encrypt(b'Secret Message')
print("Encrypted:", ciphertext)

# Decrypt
private_key_obj = RSA.import_key(private_key)
cipher_rsa = PKCS1_OAEP.new(private_key_obj)
plaintext = cipher_rsa.decrypt(ciphertext)
print("Decrypted:", plaintext.decode())
