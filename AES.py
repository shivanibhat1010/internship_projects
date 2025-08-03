from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

# Key must be 16, 24, or 32 bytes long
key = get_random_bytes(16)
cipher = AES.new(key, AES.MODE_CBC)
data = b"This is a secret message"
ciphertext = cipher.encrypt(pad(data, AES.block_size))

# Decryption
decipher = AES.new(key, AES.MODE_CBC, cipher.iv)
plaintext = unpad(decipher.decrypt(ciphertext), AES.block_size)

print("Original:", data)
print("Encrypted:", ciphertext.hex())
print("Decrypted:", plaintext)
