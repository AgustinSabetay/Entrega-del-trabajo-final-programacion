from funciones import ordenar_burbuja, aplicar_operacion, leer_entero


def promedio(datos):
    suma = 0

    for numero in datos:
        suma = suma + numero

    return suma / len(datos)


def calcular_promedio_geometrico(datos):
    producto = 1

    for numero in datos:
        if numero < 0:
            return None
        if numero == 0:
            return 0
        producto = producto * numero

    return producto ** (1 / len(datos))


def calcular_maximo(datos):
    mayor = datos[0]

    for numero in datos:
        if numero > mayor:
            mayor = numero

    return mayor


def calcular_minimo(datos):
    menor = datos[0]

    for numero in datos:
        if numero < menor:
            menor = numero

    return menor


def calcular_mediana(datos):
    datos_ordenados = ordenar_burbuja(datos.copy())
    cantidad = len(datos_ordenados)
    medio = cantidad // 2

    if cantidad % 2 == 0:
        return (datos_ordenados[medio - 1] +
                datos_ordenados[medio]) / 2
    else:
        return datos_ordenados[medio]


def calcular_varianza(datos):
    media = promedio(datos)
    suma = 0

    for numero in datos:
        suma = suma + (numero - media) ** 2

    return suma / len(datos)


def calcular_desvio_estandar(datos):
    return calcular_varianza(datos) ** 0.5


def calcular_cuartiles(datos):
    datos_ordenados = ordenar_burbuja(datos.copy())
    cantidad = len(datos_ordenados)
    medio = cantidad // 2

    if cantidad == 1:
        return (datos_ordenados[0], datos_ordenados[0], datos_ordenados[0])

    if cantidad % 2 == 0:
        mitad_inferior = datos_ordenados[:medio]
        mitad_superior = datos_ordenados[medio:]
    else:
        mitad_inferior = datos_ordenados[:medio]
        mitad_superior = datos_ordenados[medio + 1:]

    q1 = calcular_mediana(mitad_inferior)
    q2 = calcular_mediana(datos_ordenados)
    q3 = calcular_mediana(mitad_superior)

    return q1, q2, q3


def calcular_frecuencias(datos):
    frecuencias = {}

    for numero in datos:
        if numero in frecuencias:
            frecuencias[numero] = frecuencias[numero] + 1
        else:
            frecuencias[numero] = 1

    return frecuencias


def mostrar_estadisticas(datos):
    if len(datos) == 0:
        print("No hay datos para calcular.")
        return

    print("\nESTADISTICAS")
    print("Cantidad de datos:", len(datos))
    print("Promedio aritmetico:", aplicar_operacion(datos, promedio))
    promedio_geometrico = calcular_promedio_geometrico(datos)

    if promedio_geometrico == None:
        print("Promedio geometrico: no se calcula si hay valores negativos.")
    else:
        print("Promedio geometrico:", promedio_geometrico)

    print("Maximo:", aplicar_operacion(datos, calcular_maximo))
    print("Minimo:", aplicar_operacion(datos, calcular_minimo))
    print("Mediana:", calcular_mediana(datos))
    print("Varianza:", calcular_varianza(datos))
    print("Desvio estandar:", calcular_desvio_estandar(datos))

    q1, q2, q3 = calcular_cuartiles(datos)
    print("Primer cuartil (Q1):", q1)
    print("Segundo cuartil (Q2):", q2)
    print("Tercer cuartil (Q3):", q3)

    print("Frecuencias:")
    frecuencias = calcular_frecuencias(datos)

    for numero in frecuencias:
        print(numero, "aparece", frecuencias[numero], "veces")


def seleccionar_datos(proyectos):
    if len(proyectos) == 0:
        print("No hay proyectos cargados.")
        return

    for i in range(len(proyectos)):
        print(i + 1, "-", proyectos[i]["nombre"])

    opcion = leer_entero("Seleccione un proyecto: ", 1, len(proyectos))
    proyecto = proyectos[opcion - 1]

    if len(proyecto["tablas"]) == 0:
        print("Este proyecto no tiene tablas.")
        return

    for i in range(len(proyecto["tablas"])):
        print(i + 1, "-", proyecto["tablas"][i]["nombre"])

    opcion = leer_entero("Seleccione una tabla: ", 1, len(proyecto["tablas"]))
    tabla = proyecto["tablas"][opcion - 1]

    columnas_numericas = []

    for i in range(len(tabla["columnas"])):
        if tabla["columnas"][i]["tipo"] == "numero":
            columnas_numericas.append(i)

    if len(columnas_numericas) == 0:
        print("La tabla no tiene columnas numericas.")
        return

    print("Columnas numericas:")

    for i in range(len(columnas_numericas)):
        posicion = columnas_numericas[i]
        print(i + 1, "-", tabla["columnas"][posicion]["nombre"])

    opcion = leer_entero("Seleccione una columna: ", 1, len(columnas_numericas))
    posicion = columnas_numericas[opcion - 1]

    datos = []

    for fila in tabla["filas"]:
        datos.append(fila[posicion])

    mostrar_estadisticas(datos)
