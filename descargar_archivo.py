from urllib.request import urlretrieve

# URL del archivo .fasta
url = "https://github.com/biopython/biopython/raw/master/Doc/examples/ls_orchid.fasta"

# Nombre del archivo local donde se guardará
output_file = "ls_orchid.fasta"

# Descargar el archivo
urlretrieve(url, output_file)

print(f"Archivo descargado como: {output_file}")