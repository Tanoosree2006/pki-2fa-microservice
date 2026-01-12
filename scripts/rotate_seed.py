import secrets
import os

os.makedirs("data", exist_ok=True)

with open("data/seed.txt", "w") as f:
    f.write(secrets.token_hex(32))
