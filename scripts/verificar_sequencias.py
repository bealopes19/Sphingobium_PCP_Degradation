from Bio import SeqIO

# Caminhos dos ficheiros
gene_file = "data/sequences/pcpB_gene.fasta"
protein_file = "data/sequences/pcpB_protein.fasta"

# Ler as sequências
gene = SeqIO.read(gene_file, "fasta")
protein = SeqIO.read(protein_file, "fasta")

# Mostrar informações
print("=== GENE pcpB ===")
print("ID:", gene.id)
print("Comprimento:", len(gene.seq), "nucleótidos")

print("\n=== PROTEÍNA PcpB ===")
print("ID:", protein.id)
print("Comprimento:", len(protein.seq), "aminoácidos")