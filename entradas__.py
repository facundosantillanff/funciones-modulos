from validate import validate_number, validate_length

def get_int(mensaje, mensaje_error, minimo, maximo, reintentos):
    for i in range(reintentos):
        numero = int(input(mensaje))
        if validate_number(numero, minimo, maximo):
            return numero
        print(mensaje_error)
    return None

def get_float(mensaje, mensaje_error, minimo, maximo, reintentos):
    for i in range(reintentos):
        numero = float(input(mensaje))
        if validate_number(numero, minimo, maximo):
            return numero
        print(mensaje_error)
    return None

def get_string(mensaje, mensaje_error, minimo, maximo, reintentos):
    for i in range(reintentos):
        cadena = input(mensaje)
        if validate_length(cadena, minimo, maximo):
            return cadena
        print(mensaje_error)
    return None