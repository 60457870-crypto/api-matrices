import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
MINUTOS_EXPIRA = 60


def verificar_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode(), password_hash.encode())


def crear_token(username: str) -> str:
    expira = datetime.now(timezone.utc) + timedelta(minutes=MINUTOS_EXPIRA)
    datos = {"sub": username, "exp": expira}
    return jwt.encode(datos, SECRET_KEY, algorithm=ALGORITHM)


def leer_token(token: str) -> str:
    datos = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return datos["sub"]