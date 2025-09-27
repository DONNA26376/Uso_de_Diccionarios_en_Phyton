
def mostrar(titulo, dic):
    """Función para mostrar el estado del diccionario."""
    print(f"\n{titulo}")
    # Recorremos las claves y valores para imprimirlos uno por uno
    for clave, valor in dic.items():
        print(f"  {clave}: {valor}")


def main():
    # -----------------------------------------------------------
    # PASO 1: Crear el diccionario
    # -----------------------------------------------------------
    # Creamos un diccionario llamado 'informacion_personal':
    # - 'nombre' : nombre de la persona (cadena)
    # - 'edad'   : edad (entero)
    # - 'ciudad' : ciudad de residencia (cadena)

    informacion_personal = {
        "nombre": "Laura Miranda",   # valor de tipo str
        "edad": 45,                 # valor de tipo int
        "ciudad": "Guayaquil"     # valor de tipo str
    }

    # Mostramos el diccionario inicial para ver cómo quedó.
    mostrar("Paso 1 - Diccionario inicial:", informacion_personal)

    # -----------------------------------------------------------
    # PASO 2.A: Acceder al valor asociado con la clave 'ciudad'
    # -----------------------------------------------------------
    # Para acceder a un valor en un diccionario usamos la sintaxis:
    # diccionario["clave"]. Esto devuelve directamente el valor asociado.
    ciudad_original = informacion_personal["ciudad"]  # lee el valor asociado a 'ciudad'
    print("Paso 2 - Acceso a 'ciudad':")
    print("  Ciudad original:", ciudad_original)

    # -----------------------------------------------------------
    # PASO 2.B: Modificar el valor de 'ciudad'
    # -----------------------------------------------------------
    # Para cambiar el valor asociado a una clave basta con asignar:
    # diccionario["clave"] = nuevo_valor
    # Esto sobrescribe el valor anterior.
    informacion_personal["ciudad"] = "Quito"  # cambiamos la ciudad de 'Guayaquil' a 'Quito'
    print("Paso 2 - 'ciudad' modificada a:", informacion_personal["ciudad"])

    # -----------------------------------------------------------
    # PASO 2.C: Agregar una nueva clave 'profesion'
    # -----------------------------------------------------------
    # Para añadir una nueva clave simplemente la asignamos:
    # si la clave no existía, ahora se crea con el valor indicado.
    informacion_personal["profesion"] = "Ingeniera"
    print("Paso 2 - Se añadió la clave 'profesion' con valor:", informacion_personal["profesion"])
    mostrar("Estado después de Paso 2:", informacion_personal)

    # -----------------------------------------------------------
    # PASO 3: Verificar existencia de la clave 'telefono' y agregar si no existe
    # -----------------------------------------------------------
    # Forma común de verificar si una clave existe en el diccionario:
    # if "clave" in diccionario:
    #     ...
    # Esto devuelve True si la clave está presente (independientemente del valor que tenga).
    if "telefono" in informacion_personal:
        # Si ya existiera, mostramos su valor
        print("\nPaso 3 - La clave 'telefono' ya existe con valor:", informacion_personal["telefono"])
    else:
        # Si no existe, la creamos con un número ficticio
        informacion_personal["telefono"] = "099-123-4567"
        print("\nPaso 3 - La clave 'telefono' no existía. Se agregó con valor:", informacion_personal["telefono"])
    mostrar("Estado después de Paso 3:", informacion_personal)

    # -----------------------------------------------------------
    # PASO 4: Eliminar la clave 'edad'
    # -----------------------------------------------------------
    # Para eliminar una clave usamos pop('clave', valor_por_defecto). pop devuelve el valor eliminado.
    # Si la clave no existe y no pasamos un valor por defecto, se lanzaría KeyError.
    # Por eso usamos pop(..., None) para evitar errores si ya no existe.
    valor_eliminado = informacion_personal.pop("edad", None)
    print("\nPaso 4 - Eliminamos la clave 'edad'. Valor eliminado:", valor_eliminado)
    mostrar("Estado después de Paso 4:", informacion_personal)

    # -----------------------------------------------------------
    # PASO 5: Imprimir el diccionario final
    # -----------------------------------------------------------
    print("\nPaso 5 - Diccionario final (resultado):")
    mostrar("Diccionario final:", informacion_personal)


# Este bloque garantiza que la función main() se ejecute solo si este archivo
# se ejecuta directamente (no si se importa como módulo desde otro archivo).
if __name__ == "__main__":
    main()
