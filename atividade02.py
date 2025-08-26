from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# ------------------- CIFRA SIMETRICA -------------------
print("=== CRIPTOGRAFIA SIMETRICA ===")
key = Fernet.generate_key()
fernet = Fernet(key)

msg = "Texto secreto com chave simetrica".encode()
cifrado = fernet.encrypt(msg)
decifrado = fernet.decrypt(cifrado)

print("Mensagem original:", msg)
print("Cifrada:", cifrado)
print("Decifrada:", decifrado)

# ------------------- CIFRA ASSIMETRICA -------------------
print("\n=== CRIPTOGRAFIA ASSIMETRICA ===")
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

msg2 = "Texto secreto com chave assimetrica".encode()
cifrado2 = public_key.encrypt(
    msg2,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
decifrado2 = private_key.decrypt(
    cifrado2,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("Mensagem original:", msg2)
print("Cifrada:", cifrado2)
print("Decifrada:", decifrado2)
