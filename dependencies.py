import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from database import buscar_usuario
from security import leer_token

esquema = HTTPBearer()


def usuario_actual(credenciales: HTTPAuthorizationCredentials = Depends(esquema)):
    try:
        username = leer_token(credenciales.credentials)
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o vencido",
            headers={"WWW-Authenticate": "Bearer"},
        )

    usuario = buscar_usuario(username)
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El usuario del token ya no existe",
        )

    return {"id": usuario[0], "username": usuario[1]}