from pathlib import Path

def get_encrypted_file_name(file_name: str) -> str:
    p = Path(file_name)
    stem = p.stem
    i = stem.find("_decrypted")
    if i != -1:
        stem = stem[:i]
    return f"{stem}_encrypted{p.suffix}"

def get_decrypted_file_name(file_name: str) -> str:
    p = Path(file_name)
    stem = p.stem
    i = stem.find("_encrypted")
    if i != -1:
        stem = stem[:i]
    return f"{stem}_decrypted{p.suffix}"
