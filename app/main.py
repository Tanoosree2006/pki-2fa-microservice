from fastapi import FastAPI
from pydantic import BaseModel
import os
import pyotp
import base64

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA1

# 1. CREATE app FIRST
app = FastAPI()

SEED_FILE = "data/seed.txt"
PRIVATE_KEY_FILE = "student_private.pem"


class SeedRequest(BaseModel):
    seed: str


class VerifyRequest(BaseModel):
    code: str | int


@app.post("/decrypt-seed")
def decrypt_seed(req: SeedRequest):
    try:
        with open(PRIVATE_KEY_FILE, "rb") as f:
            private_key = RSA.import_key(f.read())

        cipher = PKCS1_OAEP.new(private_key, hashAlgo=SHA1)

        data = req.seed.strip()
        missing = len(data) % 4
        if missing:
            data += "=" * (4 - missing)

        encrypted_bytes = base64.b64decode(data)

        decrypted_bytes = cipher.decrypt(encrypted_bytes)
        seed = decrypted_bytes.decode().strip()

        os.makedirs("data", exist_ok=True)
        with open(SEED_FILE, "w") as f:
            f.write(seed)

        return {"status": "seed decrypted and stored"}

    except Exception as e:
        return {"error": str(e)}



@app.get("/generate-2fa")
def generate_2fa():
    try:
        if not os.path.exists(SEED_FILE):
            return {"error": "seed file missing"}

        with open(SEED_FILE) as f:
            seed = f.read().strip()

        if not seed:
            return {"error": "seed empty"}

        totp = pyotp.TOTP(seed)
        return {"code": totp.now()}

    except Exception as e:
        return {"error": str(e)}


@app.post("/verify-2fa")
def verify_2fa(req: VerifyRequest):
    try:
        with open(SEED_FILE) as f:
            seed = f.read().strip()

        totp = pyotp.TOTP(seed)

        if totp.verify(str(req.code)):
            return {"valid": True}
        return {"valid": False}

    except Exception as e:
        return {"error": str(e)}
