# 🔐 Enterprise Authentication Service

A production-ready Authentication & Authorization Service built using **FastAPI**, **PostgreSQL**, **JWT**, **OTP Email Verification**, and **Clean Architecture**.

This project provides a reusable authentication module that can be integrated into any enterprise application.

---

# Features

- User Registration
- Email Verification using OTP
- Secure Login
- JWT Authentication
- Access Token
- Refresh Token
- Forgot Password
- Reset Password
- Change Password
- Refresh Access Token
- Logout
- Password Hashing (bcrypt)
- PostgreSQL Database
- Repository Pattern
- Service Layer
- Clean Architecture
- Custom Exception Handling
- Request Logging
- Request ID Middleware
- Authentication Middleware
- Email Service
- SQL Query Separation
- Environment Configuration

---

# Tech Stack

- FastAPI
- PostgreSQL
- Psycopg3
- Passlib
- bcrypt
- JWT
- SMTP
- Python 3.11+

---

# Project Structure

```
auth-project/
│
├── app/
│
├── auth/
│   ├── api/
│   ├── controllers/
│   ├── services/
│   ├── repositories/
│   ├── middleware/
│   ├── schemas/
│   ├── sql/
│   ├── exceptions/
│   ├── dependencies/
│   ├── constants/
│   └── utils/
│
├── shared/
│   ├── database/
│   ├── middleware/
│   ├── logger/
│   ├── constants/
│   └── helpers/
│
├── uploads/
│
├── tests/
│
├── requirements.txt
├── .env
├── README.md
└── main.py
```

---

# Architecture

```
API
   │
Controller
   │
Service
   │
Repository
   │
Database
```

Clean separation of concerns.

---

# Authentication Flow

## Register

```
Client
   │
POST /register
   │
Create User
   │
Generate OTP
   │
Store OTP
   │
Send Email
```

---

## Verify Email

```
Client
   │
POST /verify-email
   │
Validate OTP
   │
Mark OTP Used
   │
Verify User
```

---

## Login

```
Client
   │
POST /login
   │
Verify Password
   │
Generate JWT
   │
Return Tokens
```

---

## Forgot Password

```
Client
   │
POST /forgot-password
   │
Generate OTP
   │
Store OTP
   │
Send Email
```

---

## Reset Password

```
Client
   │
POST /reset-password
   │
Validate OTP
   │
Hash Password
   │
Update Password
```

---

## Change Password

```
Authenticated User
      │
Verify Current Password
      │
Hash New Password
      │
Update Password
```

---

# Database Tables

## users

| Column | Type |
|----------|------|
| id | BIGSERIAL |
| first_name | VARCHAR |
| last_name | VARCHAR |
| email | VARCHAR |
| password_hash | TEXT |
| is_verified | BOOLEAN |
| is_active | BOOLEAN |
| created_at | TIMESTAMP |
| updated_at | TIMESTAMP |

---

## otp_verifications

| Column | Type |
|----------|------|
| id | BIGSERIAL |
| user_id | BIGINT |
| otp_code | VARCHAR |
| otp_type | VARCHAR |
| expires_at | TIMESTAMP |
| is_used | BOOLEAN |
| created_at | TIMESTAMP |

---

## refresh_tokens

| Column | Type |
|----------|------|
| id | BIGSERIAL |
| user_id | BIGINT |
| token | TEXT |
| expires_at | TIMESTAMP |
| revoked | BOOLEAN |

---

## user_sessions

| Column | Type |
|----------|------|
| id | BIGSERIAL |
| user_id | BIGINT |
| device |
| ip_address |
| user_agent |
| login_at |

---

# API Endpoints

## Authentication

| Method | Endpoint |
|----------|----------|
| POST | /api/v1/auth/register |
| POST | /api/v1/auth/verify-email |
| POST | /api/v1/auth/login |
| POST | /api/v1/auth/forgot-password |
| POST | /api/v1/auth/reset-password |
| PUT | /api/v1/auth/change-password |
| POST | /api/v1/auth/refresh-token |
| POST | /api/v1/auth/logout |

---

# Environment Variables

Create a `.env`

```env
APP_NAME=Authentication Service

HOST=0.0.0.0
PORT=8003

DATABASE_URL=postgresql://postgres:password@localhost:5432/auth_db

SECRET_KEY=your_secret_key

ACCESS_TOKEN_EXPIRE_MINUTES=30

REFRESH_TOKEN_EXPIRE_DAYS=7

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password

OTP_LENGTH=6
OTP_EXPIRY_MINUTES=10
```

---

# Installation

Clone repository

```bash
git clone https://github.com/yourusername/auth-project.git
```

Create virtual environment

```bash
python3 -m venv venv
```

Activate

Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8003
```

---

# Swagger

```
http://localhost:8003/docs
```

---

# Password Security

Passwords are hashed using

```
bcrypt
```

via

```
Passlib CryptContext
```

No plain passwords are stored.

---

# JWT Authentication

Every successful login returns

```json
{
    "access_token": "...",
    "refresh_token": "...",
    "user": {}
}
```

Use

```
Authorization: Bearer <access_token>
```

for protected APIs.

---

# Error Responses

Example

```json
{
    "success": false,
    "message": "Invalid email or password."
}
```

---

# Logging

Project includes

- Request Logger
- Exception Logger
- Request ID Middleware

Example

```
POST /login
Status : 200
Time : 140ms
```

---

# Security Features

- Password Hashing
- JWT Authentication
- Email Verification
- OTP Expiry
- OTP One-Time Use
- Refresh Token
- Protected Routes
- Secure Password Reset
- Authentication Middleware

---

# Future Improvements

- Redis OTP Storage
- Redis Token Blacklist
- Multi-Factor Authentication (MFA)
- OAuth Login (Google/GitHub)
- Rate Limiting
- Device Management
- Session Revocation
- Audit Logs
- Docker Support
- Kubernetes Deployment
- CI/CD Pipeline
- Role-Based Access Control (RBAC)
- API Versioning

---

# Author

**Sagar Rathod**

Backend Engineer | AI Engineer | Cloud & DevOps Engineer

GitHub:
https://github.com/sagar-rathod-tech53

LinkedIn:
https://linkedin.com/in/sagar-rathod

---

# License

MIT License