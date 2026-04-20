# Validate.py

def validate_number(valor: str, minimo: float, maximo: float, tipo: str) -> float | None:
    try:
        if tipo == "int":
            numero = int(valor)
        elif tipo == "float":
            numero = float(valor)
        else:
            print(" Tipo inválido")
            return None

        if minimo <= numero <= maximo:
            print(" Número válido:", numero)
            return numero
        else:
            print(" Número fuera de rango")
            return None
    except ValueError:
        print(" Valor no numérico")
        return None


def validate_length(cadena: str, longitud: int) -> str | None:
    if len(cadena) == longitud:
        print(" Cadena válida:", cadena)
        return cadena
    else:
        print(" Longitud incorrecta")
        return None
