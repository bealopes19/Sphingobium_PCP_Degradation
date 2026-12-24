
from Bio import Blast
import pandas as pd
from pathlib import Path

# Caminhos dos ficheiros
PROJECT_DIR = Path(__file__).resolve().parents[2]

XML_FILE = PROJECT_DIR / "data" / "blast_results" / "pcpB" / "pcpB_blast_results.xml"

OUTPUT_DIR = PROJECT_DIR / "results" / "pcpB" / "tables"


# Ler os resultados BLAST
blast_record = Blast.read(str(XML_FILE))

print("Programa:", blast_record.program)
print("Base de dados:", blast_record.db)
print("Número de hits:", len(blast_record))


# Analisar os melhores alinhamentos
E_VALUE_THRESHOLD = 1e-5

rows = []

for hit in blast_record:

    best = hit[0]

    evalue = best.annotations["evalue"]
    identity = best.annotations["identity"]
    alignment_length = best.length

    identity_percent = 100 * identity / alignment_length

    if evalue < E_VALUE_THRESHOLD:

        rows.append({
            "accession": hit.target.name,
            "description": hit.target.description,
            "evalue": evalue,
            "identity_percent": identity_percent,
            "alignment_length": alignment_length,
            "number_hsps": len(hit)
        })


# Criar tabela com pandas
df = pd.DataFrame(rows)

if not df.empty:
    df = df.sort_values("evalue")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "pcpB_blast_analysis.csv"
    df.to_csv(output_file, index=False)

    print("\nResultados da análise:")
    print(df.head(10))

    print("\nTabela guardada em:", output_file)

else:
    print("Não foram encontrados hits abaixo do limite de E-value.")

