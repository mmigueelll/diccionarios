#    FUNCION = BLOQUE DE CÓDIGO REPETITIVO


#1. Función sin parámetros:
def saludar():  #nombre de una funcion va muy de la mano con una acción (verbo)
    print("¡Bienvenido al sistema!") #declaración o creación de la función (cómo se llama la funcion y lo que hace la funcion)

#Invocaión de la función:
saludar()
saludar()
saludar()


#2. Función con párametros:
def saludar_usuario(nombre): #párametro 'nombre' es distinto a una variable llamada 'nombre'
    print(f"¡Hola, {nombre}! Bienvenido.")

    #un párametro nace y muere dentro de una misma función

saludar_usuario("Ana")
saludar_usuario("Luis")


#3. Función con retorno:
def sumar(a,b):
    resultado = a + b
    return resultado # retorna el valor de la operación, que luego puede ser almacenado en una variable o imprimirlo

total= sumar(5,3)
print(f"La suma es: {total}")
print(sumar(10,20))

#4. Párametros con valor por defecto:
def crear_usuario(nombre, rol="estudiante"): #rol tiene un valor por defecto: 'estudiante'
    print(f"Usuario: {nombre} | Rol: {rol}")

crear_usuario("María")
crear_usuario("Pedro", "administrador")
crear_usuario("Laura", rol="docente")

#5. Función con validación:
def es_mayor_de_edad(edad):
    if edad >=10:
        return True #cuando la funcion se encuentra con un return, la función termina inmediatamente
    return False

edad = int(input("Ingresa tu edad: "))
if es_mayor_de_edad(edad):
    print("Acceso permitido.")
else:
    print("Acceso denegado.")

#6. Función de validacion compuesta:
def validar_contrasena(contrasena):
    if len(contrasena) < 8:
        return False, "Mínimo 8 caracteres"
    tiene_numero = False
    for caracter in contrasena:
        if caracter.isdigit():
            tiene_numero=True
    if not tiene_numero:
        return False, "Debe contener al menos un número"
    return True, "Contraseña válida"

clave = input("Crea tu contraseña: ")
valida, mensaje = validar_contrasena(clave)
print(mensaje)

#7. Función para menú:
def mostrar_menu():
    print("\n--- Menú Principal ---")
    print("1. Ver productos")
    print("2. Agregar producto")
    print("3. Salir")

def ver_productos():
    print("Lista de procutos: [vacia]")

def agregar_producto():
    nombre = input("Nombre del producto: ")
    print(f"{nombre} agregado correctamente!")

def ejecutar_menu():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        if opcion == "1":
            ver_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            print("Hasta la próxima!")
            break
        else:
            print("Opción incorrecta.")
ejecutar_menu()


#8. Funcion que recibe y modifica una lista:
def agregar_tarea(lista_tareas:list, tarea):    #:list para hacer saber que es una lista
    lista_tareas.append(tarea)                  #:dict para hacer saber que es un diccionario
    print(f"Tarea: {tarea} agregada.")

def mostrar_tareas(lista_tareas):
    if not lista_tareas:
        print("No hay tareas pendientes.")
        return
        
    print("Tareas pendientes:")
    for i, tarea in enumerate(lista_tareas,1):  #enumerate entrega la posición y luego entrega el valor de la posición en ese orden 
        print(f"  {i}. {tarea}")

mis_tareas = []
agregar_tarea(mis_tareas, "Estudiar python")
agregar_tarea(mis_tareas, "Hacer ejercicio")
mostrar_tareas(mis_tareas)


#9. Sistema completo integrado:
def validar_nota(nota):
    if nota >= 1 and nota <= 7:
        return True
    return False

def agregar_nota(notas, alumno, nota):
    if not validar_nota(nota):
        print("Nota inválida. Debe estar entre 1.0 y 7.0")
        return
    notas.append({"alumno":alumno, "nota":nota})
    print(f"Nota de {alumno} registrada.")

def mostrar_promedio(notas):
    if not notas:
        print("Sin notas regitradas")
        return
    total = 0
    for registro in notas:
        total += registro["nota"]
    promedio = total/len(notas)
    print(f"Promedio del estudiante: {promedio:.1f}")

registro = []
agregar_nota(registro,"Ana",6.5)
agregar_nota(registro,"Luis",4.0)
agregar_nota(registro,"Pedro",7.0)
mostrar_promedio(registro)