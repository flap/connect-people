"""Configuração da aplicação via variáveis de ambiente."""

import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./connect_people.db")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-insecure-change-me-please-32b!")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
]

# Régua de níveis (ordem crescente). Configurável por variável de ambiente.
LEVELS = [
    level.strip()
    for level in os.getenv("LEVELS", "iniciante,junior,pleno,senior").split(",")
    if level.strip()
]

# Quantidade de aprovações no nível atual para elegibilidade à progressão.
APPROVALS_FOR_PROMOTION = int(os.getenv("APPROVALS_FOR_PROMOTION", "2"))

# Hash de senha (PBKDF2-HMAC-SHA256).
PBKDF2_ITERATIONS = int(os.getenv("PBKDF2_ITERATIONS", "210000"))