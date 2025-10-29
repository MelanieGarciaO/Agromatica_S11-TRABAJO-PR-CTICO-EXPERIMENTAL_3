# ------------------------------------------------------------
# SESIÓN 3: Visualización de secuencias con Matplotlib
# Autor: Melanie García
# Descripción: Visualización de longitudes y composición de bases de secuencias FASTA
# ------------------------------------------------------------

from Bio import SeqIO
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1. Leer las secuencias del archivo FASTA
archivo = "ls_orchid.fasta"
ids = []
longitudes = []
secuencias = []

for record in SeqIO.parse(archivo, "fasta"):
    ids.append(record.id)
    longitudes.append(len(record.seq))
    secuencias.append(str(record.seq))

# ------------------------------------------------------------
# 2. Gráfico de barras: Longitud de las primeras 10 secuencias
plt.figure(figsize=(10,6))
plt.bar(ids[:10], longitudes[:10], color='skyblue')
plt.xticks(rotation=90)
plt.ylabel("Longitud (bases)")
plt.title("Longitud de las primeras 10 secuencias de orquídeas")
plt.tight_layout()

# Guardar gráfico como imagen
plt.savefig("grafico_longitudes.png")
plt.show()

print("✅ Gráfico de barras guardado como 'grafico_longitudes.png'")

# ------------------------------------------------------------
# 3. Gráfico de pastel: proporción de bases A, T, G, C de una secuencia

# Tomar la primera secuencia como ejemplo
if len(secuencias) > 0:
    secuencia = secuencias[0]
    conteo_bases = {
        "A": secuencia.count("A"),
        "T": secuencia.count("T"),
        "G": secuencia.count("G"),
        "C": secuencia.count("C")
    }

    etiquetas = list(conteo_bases.keys())
    valores = list(conteo_bases.values())
    colores = ['gold', 'lightcoral', 'lightskyblue', 'palegreen']

    plt.figure(figsize=(6, 6))
    plt.pie(valores, labels=etiquetas, colors=colores, autopct="%1.1f%%", startangle=90)
    plt.title(f"Proporción de bases (A, T, G, C)\nSecuencia: {ids[0]}")
    plt.tight_layout()

    # Guardar gráfico como imagen
    plt.savefig("grafico_proporcion_bases.png")
    plt.show()

    print("✅ Gráfico de pastel guardado como 'grafico_proporcion_bases.png'")
else:
    print("❌ No se encontraron secuencias en el archivo.")

# ------------------------------------------------------------
# 4. Preguntas de reflexión

#print("\nPREGUNTAS DE REFLEXIÓN:")
#print("1. ¿Qué patrones observas en la distribución de longitudes?")
#print("   → Las longitudes son bastante similares, lo que sugiere que las secuencias")
#print("     podrían corresponder a genes homólogos con regiones conservadas.\n")

#print("2. ¿Cuál es la utilidad de graficar las proporciones de bases?")
#print("   → Permite visualizar el contenido genético de manera rápida y detectar posibles")
#print("     sesgos o diferencias en la composición GC/AT entre secuencias.\n")