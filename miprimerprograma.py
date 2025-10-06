# --- Sección 1: Entrada de datos del usuario ---
# La función 'input()' se usa para pedir información al usuario.
# El resultado siempre es un texto (string), por eso lo guardamos en una variable.
nombre = input("¡Hola! ¿Cuál es tu nombre? ")

# Pedimos la edad. El texto de 'input()' se debe convertir a un número entero
# usando 'int()' para poder hacer operaciones matemáticas con él más tarde.
# Esto se llama "conversión de tipo" o "casting".
edad_str = input("Ahora, por favor, ingresa tu edad: ")
edad = int(edad_str)

# --- Sección 2: Procesamiento de datos y lógica del programa ---
# Usamos una estructura condicional 'if-else' para tomar decisiones.
# En este caso, verificamos si la edad es mayor o igual a 18.
if edad >= 18:
    mensaje_edad = "Ya eres mayor de edad."
else:
    mensaje_edad = "Todavía eres menor de edad."

# Realizamos un cálculo simple: estimar la edad en un futuro.
# La variable 'edad' es un número (int), lo que nos permite sumarle otro número.
edad_en_cinco_anios = edad + 5

# --- Sección 3: Salida de resultados ---
# La función 'print()' se usa para mostrar mensajes en la pantalla.
# Usamos f-strings (cadenas formateadas) para combinar texto y variables fácilmente.
print(f"\n¡Qué gusto, {nombre}!")
print(f"Tienes {edad} años. {mensaje_edad}")
print(f"En 5 años, tendrás {edad_en_cinco_anios} años.")
print("\n¡Fin del programa!")
