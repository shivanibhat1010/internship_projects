import hashlib

data = "MySecretPassword"
hash_object = hashlib.sha256(data.encode())
hex_dig = hash_object.hexdigest()

print("SHA256 Hash:", hex_dig)
