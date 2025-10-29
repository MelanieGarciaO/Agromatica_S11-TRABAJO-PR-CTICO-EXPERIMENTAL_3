# ------------------------------------------------------------
# SESIÓN 2: Lectura automatizada y análisis de varias secuencias
# Autor: Melanie García
# Descripción: Lectura y análisis estadístico de múltiples secuencias con Biopython
# ------------------------------------------------------------

# 1. Importar la librería Bio.SeqIO (pip install biopython)
from Bio import SeqIO

# ------------------------------------------------------------
# 2. Leer automáticamente todas las secuencias del archivo FASTA

archivo = "ls_orchid.fasta"
longitudes = []   # Lista para guardar la longitud de cada secuencia

print("=== LECTURA AUTOMÁTICA DE SECUENCIAS ===")
for record in SeqIO.parse(archivo, "fasta"):
    print(f"ID: {record.id}")
    print(f"Longitud: {len(record.seq)} bases\n")
    longitudes.append(len(record.seq))

# ------------------------------------------------------------
# 3. Calcular estadísticas generales

if len(longitudes) > 0:
    num_secuencias = len(longitudes)
    longitud_promedio = sum(longitudes) / num_secuencias
    secuencia_mas_larga = max(longitudes)
else:
    num_secuencias = longitud_promedio = secuencia_mas_larga = 0

# ------------------------------------------------------------
# 4. Mostrar resumen estadístico

print("=== RESUMEN ESTADÍSTICO ===")
print(f"Número total de secuencias: {num_secuencias}")
print(f"Longitud promedio: {longitud_promedio:.2f} bases")
print(f"Secuencia más larga: {secuencia_mas_larga} bases")
print("=========================================\n")

# ------------------------------------------------------------
# 5. Preguntas de reflexión

#print("PREGUNTAS DE REFLEXIÓN:")
#print("1. ¿Qué ventajas tiene automatizar la lectura de secuencias frente a copiar y pegar manualmente?")
#print("   → Permite analizar grandes volúmenes de datos rápidamente y sin errores humanos.")
#print("     Además, facilita cálculos estadísticos y procesamiento reproducible.\n")

#print("2. ¿Qué observaciones puedes hacer sobre la longitud de las secuencias del archivo?")
#print("   → Las longitudes varían ligeramente entre las secuencias de orquídeas,")
#print("     lo que podría reflejar diferencias genéticas o regiones conservadas.\n")