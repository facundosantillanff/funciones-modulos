def validate_number(numero, minimo, maximo):
    if numero >= minimo and numero <= maximo:
        return True
    return False

def validate_length(cadena, minimo, maximo):
    largo = len(cadena)
    if largo >= minimo and largo <= maximo:
        return True
    return False