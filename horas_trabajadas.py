# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Curso: Fundamentos de Programación (213022) - Grupo 370
Actividad: Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo y clasificación de la jornada laboral
Estudiante: Edwis Eduardo Jimenez Perez
Tutor: José del Carmen Gelvez

Descripción:
    El programa administra una matriz con el formato
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].
    Para cada recurso calcula el total de horas semanales y clasifica su
    jornada: "Sobretiempo" si el total es mayor a 40 horas y
    "Horario estándar" en caso contrario.

Compatibilidad:
    Usa únicamente la biblioteca estándar de Python 3 (sin módulos externos),
    por lo que se ejecuta igual en Visual Studio Code, IDLE, Thonny o en la
    terminal. El programa NO se cierra solo: siempre pregunta si se desea
    continuar o salir.
"""

# ----------------------------------------------------------------------------
# Constantes
# ----------------------------------------------------------------------------
UMBRAL_HORAS = 40                    # Más de 40 h semanales = sobretiempo
HORAS_MAX_DIA = 24                   # Un día no puede tener más de 24 horas
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
CLASIF_SOBRETIEMPO = "Sobretiempo"
CLASIF_ESTANDAR = "Horario estándar"
ANCHO_LINEA = 66


# ----------------------------------------------------------------------------
# Datos iniciales: matriz [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ----------------------------------------------------------------------------
def crear_matriz():
    """Devuelve la matriz de 4 recursos con las horas trabajadas por día."""
    matriz = [
        ["Ana Gómez",    8, 8, 9, 8, 8],     # 41 h -> Sobretiempo
        ["Carlos Ruiz",  9, 9, 10, 8, 9],    # 45 h -> Sobretiempo
        ["Laura Pérez",  8, 8, 8, 8, 8],     # 40 h -> Horario estándar (límite)
        ["Mateo Díaz",   7, 8, 6, 8, 7],     # 36 h -> Horario estándar
    ]
    return matriz


# ----------------------------------------------------------------------------
# Módulos (funciones) de la lógica de negocio
# ----------------------------------------------------------------------------
def calcular_total_horas(registro):
    """Suma las horas de lunes a viernes (columnas 1 a 5) de un recurso."""
    total = 0
    for indice in range(1, len(registro)):
        total = total + registro[indice]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el umbral de 40 horas semanales."""
    if total_horas > UMBRAL_HORAS:
        return CLASIF_SOBRETIEMPO
    return CLASIF_ESTANDAR


def evaluar_recurso(registro):
    """
    Función principal del problema: para un recurso calcula la suma total
    de horas semanales y clasifica su jornada laboral.
    Devuelve una tupla (nombre, total_horas, clasificacion).
    """
    nombre = registro[0]
    total = calcular_total_horas(registro)
    clasificacion = clasificar_jornada(total)
    return nombre, total, clasificacion


def buscar_recurso(matriz, nombre):
    """Devuelve el índice del recurso (sin importar mayúsculas) o -1."""
    for i in range(len(matriz)):
        if matriz[i][0].lower() == nombre.lower():
            return i
    return -1


# ----------------------------------------------------------------------------
# Presentación
# ----------------------------------------------------------------------------
def linea(caracter="-"):
    print(caracter * ANCHO_LINEA)


def formatear_horas(valor):
    """Muestra 40 en lugar de 40.0 cuando el valor es entero."""
    if float(valor).is_integer():
        return str(int(valor))
    return f"{valor:.1f}"


def mostrar_matriz(matriz):
    """Imprime la matriz tal como está almacenada (horas por día)."""
    linea("=")
    print("HORAS REGISTRADAS POR DÍA")
    linea("=")
    encabezado = f"{'Recurso':<14}" + "".join(f"{d[:3]:>6}" for d in DIAS)
    print(encabezado)
    linea()
    for fila in matriz:
        texto = f"{fila[0]:<14}"
        for i in range(1, len(fila)):
            texto += f"{formatear_horas(fila[i]):>6}"
        print(texto)
    linea()


def mostrar_informe(matriz):
    """Imprime el informe: nombre, total semanal y clasificación."""
    linea("=")
    print("INFORME DE JORNADA LABORAL SEMANAL")
    linea("=")
    print(f"{'Recurso':<16}{'Total horas':>12}   {'Clasificación'}")
    linea()
    cantidad_sobretiempo = 0
    total_equipo = 0
    for fila in matriz:
        nombre, total, clasificacion = evaluar_recurso(fila)
        print(f"{nombre:<16}{formatear_horas(total):>12}   {clasificacion}")
        total_equipo = total_equipo + total
        if clasificacion == CLASIF_SOBRETIEMPO:
            cantidad_sobretiempo += 1
    linea()
    print(f"Total de horas del equipo: {formatear_horas(total_equipo)}")
    print(f"Recursos en sobretiempo:   {cantidad_sobretiempo} de {len(matriz)}")
    linea("=")


# ----------------------------------------------------------------------------
# Lectura segura de datos
# ----------------------------------------------------------------------------
def leer_horas(mensaje):
    """Lee las horas de un día. Repite hasta que sea un número entre 0 y 24."""
    while True:
        dato = input(mensaje).strip().replace(",", ".")
        try:
            horas = float(dato)
        except ValueError:
            print("  [!] Dato no válido. Escriba un número (ej.: 8 u 8.5).")
            continue
        if horas < 0 or horas > HORAS_MAX_DIA:
            print(f"  [!] Las horas deben estar entre 0 y {HORAS_MAX_DIA}.")
            continue
        return horas


def leer_opcion(mensaje, validas):
    """Lee una opción y repite hasta que sea una de las opciones válidas."""
    while True:
        dato = input(mensaje).strip()
        if dato in validas:
            return dato
        print("  [!] Opción no válida. Elija una de: " + ", ".join(validas))


def preguntar_si_no(mensaje):
    """Pregunta S/N y devuelve True para sí, False para no."""
    while True:
        dato = input(mensaje).strip().lower()
        if dato in ("s", "si", "sí"):
            return True
        if dato in ("n", "no"):
            return False
        print("  [!] Responda S (sí) o N (no).")


# ----------------------------------------------------------------------------
# Opciones del menú
# ----------------------------------------------------------------------------
def opcion_informe(matriz):
    """Opción 1: muestra la matriz y el informe de todos los recursos."""
    mostrar_matriz(matriz)
    mostrar_informe(matriz)


def opcion_consultar(matriz):
    """Opción 2: consulta un recurso por su nombre."""
    while True:
        nombre = input("Nombre del recurso a consultar: ").strip()
        indice = buscar_recurso(matriz, nombre)
        if indice == -1:
            print("  [!] No existe ese recurso. Recursos disponibles: "
                  + ", ".join(fila[0] for fila in matriz))
        else:
            n, total, clasif = evaluar_recurso(matriz[indice])
            linea()
            print(f"Recurso: {n}")
            for i in range(len(DIAS)):
                print(f"  {DIAS[i]:<10}: {formatear_horas(matriz[indice][i + 1])} h")
            print(f"  Total semanal: {formatear_horas(total)} h")
            print(f"  Clasificación: {clasif}")
            linea()
        if not preguntar_si_no("¿Desea consultar otro recurso? (S/N): "):
            break


def opcion_modificar(matriz):
    """Opción 3: cambia las horas de un recurso existente."""
    while True:
        nombre = input("Nombre del recurso a modificar: ").strip()
        indice = buscar_recurso(matriz, nombre)
        if indice == -1:
            print("  [!] No existe ese recurso. Recursos disponibles: "
                  + ", ".join(fila[0] for fila in matriz))
        else:
            print(f"Registre las horas de {matriz[indice][0]}:")
            for i in range(len(DIAS)):
                matriz[indice][i + 1] = leer_horas(f"  {DIAS[i]}: ")
            n, total, clasif = evaluar_recurso(matriz[indice])
            print(f"-> Datos actualizados. Total: {formatear_horas(total)} h "
                  f"({clasif}).")
        if not preguntar_si_no("¿Desea modificar otro recurso? (S/N): "):
            break


# ----------------------------------------------------------------------------
# Programa principal
# ----------------------------------------------------------------------------
def mostrar_menu():
    linea("=")
    print("CONTROL DE JORNADA LABORAL - Equipo de trabajo")
    linea("=")
    print("  1. Ver informe de jornada de todo el equipo")
    print("  2. Consultar un recurso")
    print("  3. Modificar las horas de un recurso")
    print("  4. Salir")
    linea()


def principal():
    matriz = crear_matriz()
    salir = False
    while not salir:
        mostrar_menu()
        opcion = leer_opcion("Elija una opción (1-4): ", ["1", "2", "3", "4"])
        if opcion == "1":
            opcion_informe(matriz)
        elif opcion == "2":
            opcion_consultar(matriz)
        elif opcion == "3":
            opcion_modificar(matriz)
        else:
            if preguntar_si_no("¿Está seguro de que desea salir? (S/N): "):
                salir = True
    print("\nGracias por usar el programa. ¡Hasta pronto!")
    input("Presione Enter para cerrar...")


if __name__ == "__main__":
    principal()
