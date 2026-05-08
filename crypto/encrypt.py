from crypto.utils import get_encrypted_file_name
import hashlib

def encrypt(flag_bytes: bytes, nonce: bytes, data: bytes) -> bytes:
    out = bytearray()

    counter = 0
    while len(out) < len(data):
        block = hashlib.sha256(
            flag_bytes + nonce + counter.to_bytes(8, "big")
        ).digest()

        out.extend(block)
        counter += 1

    keystream = out[:len(data)]

    encrypted = bytes(a ^ b for a, b in zip(data, keystream))
    return encrypted

if __name__ == "__main__":

    import os

    file_name: str = str(input("Input the file name to encrypt (encrypted file will be written to {file_name}_encrypted): "))

    flag_bytes: bytes = str(input("Input the flag: ")).encode()


    data: bytes = open(file_name, "rb").read()

    nonce: bytes = os.urandom(16)

    encrypted = encrypt(flag_bytes, nonce, data)
    open(get_encrypted_file_name(file_name), "wb").write(nonce + encrypted)
    print("Encrypted the file!")
