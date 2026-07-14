def validar_texto(dato):
    return dato.strip() != ""

def validar_enteros_positivos(dato):
    try:
       numero = int(dato)
       return numero > 0
    except:
        return False
    
def validar_copias(dato):
    try:  
        numero = int(dato)
        return numero >= 0
    except:
        return False
    
def validar_novedad(dato):
    return dato.lower() == "s" or dato.lower() == "n"

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida") 

def buscar_codigo(codigo, libros, prestamos):
    codigo = codigo.upper()
    if codigo in libros and codigo in prestamos:
        return True
    else:
        return False      

def copias_genero(genero, libros, prestamos):
    total = 0
    for codigo, datos in libros.items():
        if datos[2].lower() == genero.lower():
            total = total + prestamos[codigo][1]
    print("El total de copias disponibles es:", total)

def busqueda_multa(multa_min, multa_max, libros, prestamos):

    resultados = []

    for codigo, datos in prestamos.items():
        multa = datos[0]
        copias = datos[1]
        if multa >= multa_min and multa <= multa_max and copias != 0:
            titulo = libros[codigo][0]
            resultados.append(titulo + "--" + codigo)
    resultados.sort()
    if len(resultados) > 0:
        print("Los libros encontrados son:")
        print(resultados)
    else:
        print("No hay libros en ese rango de multa.")

def actualizar_multa(codigo, nueva_multa, libros, prestamos):
    if buscar_codigo(codigo, libros, prestamos):
        codigo = codigo.upper()
        prestamos[codigo][0] = nueva_multa
        return True
    else:
        return False   

def agregar_libro(codigo, titulo, autor, genero, anio, editorial, novedad, multa, copias, libros, prestamos):
    codigo = codigo.upper()
    if codigo in libros:
        return False
    libros[codigo] = [titulo, autor, genero, anio, editorial, novedad ]

    prestamos[codigo] = [ multa, copias ]
    return True         

def eliminar_libro(codigo, libros, prestamos):
    if buscar_codigo(codigo, libros, prestamos):
        codigo = codigo.upper()
        del libros[codigo]
        del prestamos[codigo]
        return True
    else:
        return False
    

libros = {
    'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
    'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
    'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
    'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
    'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
    'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],
}

prestamos = {
        'L001': [500, 4],
        'L002': [700, 0],
        'L003': [300, 10],
        'L004': [400, 2],
        'L005': [600, 1],
        'L006': [350, 6],
}

while True:  

    print("========MENÚ PRINCIPAL========")
    print("1. Copias por género")
    print("2. Búsque4da de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")

    opcion = leer_opcion()
       
    if opcion == 1:
        genero = input("Ingrese género a consultar: ")
        copias_genero(genero, libros, prestamos)
    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Ingrese multa mínima: "))
                maximo = int(input("Ingrese multa máxima: "))
                if minimo >= 0 and maximo >= minimo:
                    break
                else:
                    print("Debe ingresar valores válidos")
            except:
                print("Debe ingresar valores enteros")
        busqueda_multa(minimo, maximo, libros, prestamos)       
            
    elif opcion == 3:
        continuar = "s"
        while continuar.lower() == "s":
            codigo = input("Ingrese código del libro: ")
            try:
                multa = int(input("Ingrese nueva multa: "))
                if multa > 0:
                    resultado = actualizar_multa(codigo, multa, libros, prestamos )
                    if resultado:
                        print("Multa actualizada")
                    else:
                        print("El código no existe")
                else:
                    print("La multa debe ser positiva")
            except:
                print("Dato inválido")
            continuar = input("¿Desea actualizar otra multa (s/n)?: ")
    elif opcion == 4:
        codigo = input("Ingrese código del libro: ")
        if buscar_codigo(codigo, libros, prestamos):
            print("El código ya existe")
        else:
            titulo = input("Ingrese título: ")
            autor = input("Ingrese autor: ")
            genero = input("Ingrese género: ")
            anio = input("Ingrese año de publicación: ")
            editorial = input("Ingrese editorial: ")
            novedad = input("¿Es novedad? (s/n): ")
            multa = input("Ingrese precio de multa: ")
            copias = input("Ingrese copias disponibles: ")
            if (validar_texto(titulo)
                and validar_texto(autor)
                and validar_texto(genero)
                and validar_entero_positivo(anio)
                and validar_texto(editorial)
                and validar_novedad(novedad)
                and validar_entero_positivo(multa)
                and validar_copias(copias)
            ):
                resultado = agregar_libro( codigo, titulo, autor, genero, int(anio), editorial, novedad.lower()=="s", 
                                          int(multa), int(copias), libros, prestamos )
                if resultado:
                    print("Libro agregado")
                else:
                    print("El código ya existe")
            else:
                print("Datos inválidos, libro no registrado")

    elif opcion == 5:
        codigo = input("Ingrese código del libro: ")
        resultado = eliminar_libro( codigo, libros, prestamos )
        if resultado:
            print("Libro eliminado")
        else:
            print("El código no existe")

    elif opcion == 6:
        print("Programa finalizado.")
        break