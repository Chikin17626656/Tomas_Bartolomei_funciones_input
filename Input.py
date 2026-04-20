#Profe, en este ejercicio tuve q poner de vuelta el codigo, porque nme tira error cuando quiero importar. nose porque



def _get_numero(mensaje: str, mensaje_error: str, minimo, maximo, reintentos: int, tipo):
    print(mensaje)
    for _ in range(reintentos + 1):
        try:
            valor = tipo(input())
            if minimo <= valor <= maximo:
                return valor
            else:
                print(mensaje_error)
        except ValueError:
            print(mensaje_error)
    return None


def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    return _get_numero(mensaje, mensaje_error, minimo, maximo, reintentos, int)


def get_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float, reintentos: int) -> float | None:
    return _get_numero(mensaje, mensaje_error, minimo, maximo, reintentos, float)


def get_string(longitud: int, mensaje: str = "Ingrese una cadena:", 
               mensaje_error: str = "Error: longitud inválida.", 
               reintentos: int = 3) -> str | None:
    print(mensaje)
    for _ in range(reintentos + 1):
        cadena = input()
        if len(cadena) == longitud:
            return cadena
        else:
            print(mensaje_error)
    return None