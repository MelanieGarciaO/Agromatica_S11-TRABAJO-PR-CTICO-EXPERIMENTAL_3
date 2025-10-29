# ------------------------------------------------------------
# SESIÓN 1: Análisis básico de secuencias con estructuras simples
# Autor: Melanie García
# Descripción: Lectura y análisis básico de una secuencia del archivo ls_orchid.fasta
# ------------------------------------------------------------

# 1. Abrir y leer el archivo .fasta
archivo = open("ls_orchid.fasta", "r")
contenido = archivo.read()
archivo.close()

# Mostrar los primeros 500 caracteres del archivo
print("=== Primeros 500 caracteres del archivo FASTA ===")
print(contenido[:500])
print("=================================================\n")

# ------------------------------------------------------------
# 2. Extraer una secuencia manualmente
secuencia = "ATGCGTACGTAGCTAGCTAGCTA"

# ------------------------------------------------------------
# 3. Funciones para analizar la secuencia

def calcular_longitud(seq):
    # Devuelve la longitud de la secuencia
    return len(seq)

def contar_bases(seq):
    # Cuenta cuántas veces aparece cada base
    bases = {
        "A": seq.count("A"),
        "T": seq.count("T"),
        "C": seq.count("C"),
        "G": seq.count("G")
    }
    return bases

def calcular_gc(seq):
    # Calcula el porcentaje de bases G y C
    g = seq.count("G")
    c = seq.count("C")
    total = calcular_longitud(seq) # longitud
    if total == 0:
        return 0

    return ((g+c)/total)*100

# ------------------------------------------------------------
# 4. Análisis de la secuencia

longitud = calcular_longitud(secuencia)
conteo = contar_bases(secuencia)
porcentaje_gc = calcular_gc(secuencia)

# ------------------------------------------------------------
# 5. Mostrar resultados

print("=== RESULTADOS DEL ANÁLISIS BÁSICO ===")
print(f"Secuencia: {secuencia}")
print(f"Longitud: {longitud} bases")
print("Conteo de bases:")
for base, cantidad in conteo.items():
    print(f"  {base}: {cantidad}")
print(f"Porcentaje GC: {porcentaje_gc:.2f}%")
print("======================================\n")

# ------------------------------------------------------------
# 6. Preguntas de reflexión

#print("PREGUNTAS DE REFLEXIÓN:")
#print("1. ¿Por qué es importante conocer la proporción GC en una secuencia de DNA?")
#print("   → Porque la proporción GC afecta la estabilidad del ADN, la temperatura de fusión")
#print("     y puede influir en la expresión génica y evolución de los organismos.\n")

#print("2. ¿Qué dificultades encontraste al manipular secuencias como texto plano?")
#print("   → Es fácil cometer errores al contar manualmente o procesar caracteres,")
#print("     ya que no hay validación automática de bases o formato de secuencia.")