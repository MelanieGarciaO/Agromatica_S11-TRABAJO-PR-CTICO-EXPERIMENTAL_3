# ------------------------------------------------------------
# SESIÓN 4: Análisis con Biopython – Traducción y búsqueda de patrones
# Autor: Melanie García
# Descripción: Traducción de secuencias de ADN a proteínas y búsqueda de motivos genéticos
# ------------------------------------------------------------

from Bio.Seq import Seq

# ------------------------------------------------------------
# 1. Secuencia de ADN (puedes usar una del archivo ls_orchid.fasta o de ejemplo)

dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")

print("=== ANÁLISIS DE SECUENCIA DE ADN ===")
print(f"Secuencia DNA: {dna}\n")

# ------------------------------------------------------------
# 2. Traducción de la secuencia a proteínas

proteina = dna.translate()
print("=== TRADUCCIÓN A PROTEÍNA ===")
print(f"Proteína: {proteina}")
print("====================================\n")

# ------------------------------------------------------------
# 3. Búsqueda de motivos genéticos (ejemplo: ATG, GCGG, CCC)

motivos = ["ATG", "GCGG", "CCC"]
resultados = []

print("=== BÚSQUEDA DE MOTIVOS GENÉTICOS ===")
for motivo in motivos:
    pos = dna.find(motivo)
    if pos == -1:
        print(f"Motivo '{motivo}' no encontrado")
        resultados.append((motivo, "No encontrado"))

    print(f"Motivo '{motivo}' encontrado en la posición {pos}")
    resultados.append((motivo, pos))
print("====================================\n")

# ------------------------------------------------------------
# 4. Crear tabla de resultados y guardar en archivo .txt

nombre_archivo = "resultados_traduccion_patrones.txt"
with open(nombre_archivo, "w") as f:
    f.write("=== RESULTADOS DE TRADUCCIÓN Y PATRONES ===\n\n")
    f.write(f"Secuencia DNA:\n{dna}\n\n")
    f.write(f"Proteína traducida:\n{proteina}\n\n")
    f.write("Motivos encontrados:\n")
    f.write("-----------------------------\n")
    f.write(f"{'Motivo':<10} | {'Posición':<10}\n")
    f.write("-----------------------------\n")
    for motivo, pos in resultados:
        f.write(f"{motivo:<10} | {pos:<10}\n")
    f.write("-----------------------------\n")

print(f"✅ Resultados guardados en el archivo: {nombre_archivo}")

# ------------------------------------------------------------
# 5. Preguntas de reflexión

#print("\nPREGUNTAS DE REFLEXIÓN:")
#print("1. ¿Qué aplicaciones reales puede tener la traducción de secuencias genéticas?")
#print("   → Permite identificar proteínas codificadas por genes, estudiar mutaciones,")
#print("     y diseñar cultivos transgénicos o vacunas basadas en ADN.\n")

#print("2. ¿Cómo se podrían usar estos análisis en el contexto del sector agropecuario?")
#print("   → En la mejora genética de plantas y animales, detección de enfermedades,")
#print("     y desarrollo de especies más resistentes a plagas o condiciones climáticas.\n")
