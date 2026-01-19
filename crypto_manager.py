import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def generate_key():
    return AESGCM.generate_key(bit_length=256)

def encrypt_file(filepath, key):
    if not os.path.exists(filepath):
        return False, "File not found."

    try:
        with open(filepath, 'rb') as f:
            data = f.read()

        aesgcm = AESGCM(key)
        nonce = os.urandom(12)
        ct = aesgcm.encrypt(nonce, data, None)

        with open(filepath + ".enc", 'wb') as f:
            f.write(nonce + ct)

        return True, f"File encrypted to {filepath}.enc"
    except Exception as e:
        return False, str(e)

def decrypt_file(filepath, key):
    if not os.path.exists(filepath):
        return False, "File not found."

    try:
        with open(filepath, 'rb') as f:
            data = f.read()

        nonce = data[:12]
        ct = data[12:]

        aesgcm = AESGCM(key)
        try:
            pt = aesgcm.decrypt(nonce, ct, None)
        except Exception:
            return False, "Decryption failed: Integrity check failed or wrong key."

        orig_path = filepath.replace(".enc", "")
        with open(orig_path, 'wb') as f:
            f.write(pt)

        return True, f"File decrypted to {orig_path}"
    except Exception as e:
        return False, str(e)
