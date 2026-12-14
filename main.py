from fastapi import Depends, FastAPI, HTTPException, status

from database import buscar_usuario
from dependencies import usuario_actual
from schemas import LoginEntrada, MatricesEntrada, TokenSalida, UsuarioSalida
from security import crear_token, verificar_password

app = FastAPI(title="API Multiplicación de Matrices")

@app.get("/")
def inicio():
    return {"mensaje": "API de multiplicación de matrices", "docs": "/docs"}

def multiplicar(a, b):
    filas_a = len(a)
    columnas_b = len(b[0])
    comunes = len(b)

    resultado = []
    for i in range(filas_a):
        fila_nueva = []
        for j in range(columnas_b):
            suma = 0
            for k in range(comunes):
                suma += a[i][k] * b[k][j]
            fila_nueva.append(suma)
        resultado.append(fila_nueva)
    return resultado


@app.post("/login", response_model=TokenSalida)
def login(datos: LoginEntrada):
    usuario = buscar_usuario(datos.username)

    if usuario is None or not verificar_password(datos.password, usuario[2]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos",
        )

    return TokenSalida(access_token=crear_token(usuario[1]))


@app.post("/multiplica")
def multiplica(datos: MatricesEntrada, usuario: dict = Depends(usuario_actual)):
    return {"resultado": multiplicar(datos.a, datos.b)}


@app.get("/credenciales", response_model=UsuarioSalida)
def credenciales(usuario: dict = Depends(usuario_actual)):
    return usuario
