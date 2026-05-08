from crypto.utils import get_decrypted_file_name
import hashlib

def decrypt(flag_bytes: bytes, nonce: bytes, data: bytes) -> bytes:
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

    file_name: str = str(input("Input the file name to decrypt (decrypted file will be written to {file_name}_decrypted): "))

    flag_bytes: bytes = str(input("Input the flag: ")).encode()

    data: bytes = open(file_name, "rb").read()
    nonce = data[:16]
    data = data[16:]
    decrypted = decrypt(flag_bytes, nonce, data)
    open(get_decrypted_file_name(file_name), "wb").write(decrypted)
    print("Decrypted the file!")
