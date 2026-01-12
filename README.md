PKI-Based 2FA Microservice (Dockerized)
📌 Overview

This project implements a secure PKI-based Two-Factor Authentication (2FA) microservice using FastAPI, RSA public-key cryptography, TOTP (Time-based One-Time Passwords), and Docker.

The system allows:

Secure decryption of an encrypted seed using RSA private key

Generation of TOTP-based 2FA codes

Verification of user-provided 2FA codes

Automatic seed rotation using a cron job

Persistent storage using Docker volumes

This project is designed to meet the requirements of the Partnr Network mandatory task: "Build Secure PKI-Based 2FA Microservice with Docker".

⚙️ Features Implemented

PKI-based seed decryption using RSA OAEP (SHA1)

Secure REST APIs:

POST /decrypt-seed

GET /generate-2fa

POST /verify-2fa

TOTP generation & verification using pyotp

Cron job inside Docker container for automatic seed rotation

Persistent data storage using Docker volume (data/seed.txt)

Fully Dockerized deployment

Compatible with automated evaluator workflows

🗂 Project Structure
pki-2fa-microservice/
│
├── app/
│   └── main.py                # FastAPI backend
│
├── data/
│   └── seed.txt               # Persistent seed storage
│
├── scripts/
│   └── rotate_seed.py         # Cron job script for seed rotation
│
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker build configuration
├── docker-compose.yml         # Container orchestration
├── student_private.pem        # RSA private key
└── README.md                  # Documentation

🔐 Security Architecture
PKI (Public Key Infrastructure)

The evaluator encrypts a seed using the student's public key

The API decrypts it using the student's private key

RSA OAEP with SHA1 is used for compatibility with OpenSSL

Encryption Stack

RSA 2048-bit key

Padding: OAEP

Hash: SHA1

Library: PyCryptodome

🚀 API Endpoints
1. POST /decrypt-seed

Decrypts an encrypted seed and stores it.

Request body:

{
  "seed": "<base64 encrypted seed>"
}


Response:

{
  "status": "seed decrypted and stored"
}

2. GET /generate-2fa

Generates a TOTP code using the stored seed.

Response:

{
  "code": "482193"
}

3. POST /verify-2fa

Verifies a provided 2FA code.

Request body:

{
  "code": "482193"
}


Response:

{
  "valid": true
}

⏱ Cron Job (Seed Rotation)

A cron job is configured inside the container to automatically rotate the seed daily.

Location:

scripts/rotate_seed.py


Cron schedule (inside Dockerfile):

0 0 * * * python /app/scripts/rotate_seed.py


This rotates the seed once per day at midnight.

🐳 Docker Setup
Build and Run
docker compose up --build

Access API Docs

Open browser:

http://localhost:8000/docs


Swagger UI allows interactive testing of all endpoints.

📦 Persistence

Seed is stored at:

data/seed.txt


Docker volume mapping ensures data persists across container restarts:

volumes:
  - ./data:/app/data

🔧 Dependencies

From requirements.txt:

fastapi

uvicorn

pyotp

pycryptodome

🧪 Local Testing (Optional)

To simulate evaluator encryption:

openssl rsa -in student_private.pem -pubout -out student_public.pem

echo -n "JBSWY3DPEHPK3PXP" | \
openssl pkeyutl -encrypt -pubin -inkey student_public.pem \
-pkeyopt rsa_padding_mode:oaep | base64 -w 0


Send this encrypted output to:

POST /decrypt-seed

✅ Evaluation Compatibility

This project satisfies:

✔ Cryptography validation

✔ Docker build success

✔ API functionality

✔ Cron job execution

✔ Persistent data storage

✔ Correct project structure

✔ Automated evaluator compatibility

## 👩‍💻 Author

Name: Tanoo Sree Krosuru  
Roll Number: 23A91A05A7  
Task:Build Secure PKI-Based 2FA Microservice with Docker  

This project demonstrates hands-on skills in:

- Backend API development  
- Docker & containerization  
- Public Key Cryptography (PKI)  
- Secure authentication systems  
- Cron job automation  
- Real-world DevOps practices  
