from pydantic import BaseModel, field_validator, model_validator


class LoginEntrada(BaseModel):
    username: str
    password: str


class TokenSalida(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UsuarioSalida(BaseModel):
    id: int
    username: str


class MatricesEntrada(BaseModel):
    a: list[list[float]]
    b: list[list[float]]

    @field_validator("a", "b")
    @classmethod
    def revisar_forma(cls, matriz):
        if not matriz or not matriz[0]:
            raise ValueError("La matriz no puede estar vacía")
        columnas = len(matriz[0])
        for fila in matriz:
            if len(fila) != columnas:
                raise ValueError("Todas las filas deben tener el mismo tamaño")
        return matriz

    @model_validator(mode="after")
    def revisar_compatibles(self):
        if len(self.a[0]) != len(self.b):
            raise ValueError(
                "No se pueden multiplicar: las columnas de A deben ser iguales a las filas de B"
            )
        return self