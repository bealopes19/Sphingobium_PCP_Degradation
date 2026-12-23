
# Análise Computacional dos Genes Envolvidos na Degradação do Pentaclorofenol

## 1. Enquadramento

Este projeto tem como objetivo realizar uma análise computacional dos genes envolvidos na degradação do pentaclorofenol (PCP) pela bactéria *Sphingobium chlorophenolicum*, estirpe L-1 (ATCC 53874).

O pentaclorofenol é um composto químico sintético que foi amplamente utilizado como pesticida e conservante da madeira. Devido à sua toxicidade e persistência no ambiente, a sua degradação por microrganismos constitui uma área relevante de investigação científica.

A estirpe L-1 de *Sphingobium chlorophenolicum* apresenta capacidade documentada de degradar o pentaclorofenol através de uma via metabólica constituída por várias etapas enzimáticas.

Neste trabalho serão estudados quatro genes associados a esta via de degradação, recorrendo a ferramentas de bioinformática, bases de dados biológicas e programação em Python.

## 2. Organismo em Estudo

- **Espécie:** *Sphingobium chlorophenolicum*
- **Estirpe:** L-1
- **Referência ATCC:** 53874
- **Composto estudado:** Pentaclorofenol (PCP)
- **Tipo de organismo:** Bactéria

## 3. Genes Selecionados

O projeto centra-se na análise de quatro genes associados a diferentes etapas da via de degradação do pentaclorofenol.

| Gene | Proteína | Função principal |
|---|---|---|
| pcpB | PcpB | Hidroxilase do pentaclorofenol |
| pcpD | PcpD | Redutase da tetracloro-p-benzoquinona |
| pcpC | PcpC | Desalogénase da tetracloro-hidroquinona |
| pcpE | PcpE | Redutase do maleylacetato |

Cada elemento do grupo será responsável pela análise aprofundada de um dos genes selecionados.

## 4. Objetivos do Projeto

Os principais objetivos deste projeto são:

- Obter e analisar as sequências de DNA e proteínas dos genes selecionados.
- Investigar a homologia entre sequências através do BLAST.
- Identificar famílias proteicas, domínios e regiões funcionais.
- Analisar estruturas tridimensionais das proteínas.
- Realizar alinhamentos múltiplos de sequências.
- Construir árvores filogenéticas para estudar relações evolutivas.
- Investigar mecanismos de regulação genética.
- Analisar variantes naturais e artificiais das sequências e os seus possíveis efeitos funcionais.
- Integrar os resultados obtidos para compreender o papel dos genes na degradação do pentaclorofenol.

## 5. Ferramentas e Recursos

Ao longo do projeto serão utilizadas as seguintes ferramentas e bases de dados:

| Ferramenta | Utilização |
|---|---|
| Python | Programação e automatização das análises |
| Biopython | Manipulação e análise de sequências biológicas |
| NCBI | Pesquisa e obtenção de sequências genéticas |
|EMBL-EBI ENA | Pesquisa e obtenção de sequências genéticas alternativo|
| BLAST | Comparação de sequências e identificação de homólogos |
| UniProt | Consulta de informação sobre proteínas |
| InterProScan | Identificação de famílias e domínios proteicos |
| PDB | Consulta de estruturas tridimensionais |
| AlphaFold | Consulta de modelos estruturais previstos |
| Jupyter Notebook | Desenvolvimento e documentação das análises |

## 6. Metodologia

O trabalho será desenvolvido através das seguintes etapas:

1. **Pesquisa bibliográfica:** recolha de informação científica sobre o organismo, os genes selecionados e a via de degradação do pentaclorofenol.
2. **Obtenção de sequências:** identificação e recolha das sequências de DNA e proteínas nas bases de dados biológicas.
3. **Análise de homologia:** comparação das sequências através do BLAST e identificação de proteínas homólogas.
4. **Caracterização funcional:** identificação de domínios, famílias proteicas e regiões funcionais.
5. **Análise estrutural:** pesquisa e análise de estruturas tridimensionais das proteínas.
6. **Análise evolutiva:** realização de alinhamentos múltiplos e construção de árvores filogenéticas.
7. **Regulação e variantes:** investigação dos mecanismos de regulação e dos efeitos de variantes nas proteínas.
8. **Integração dos resultados:** interpretação conjunta das evidências obtidas para compreender a função dos genes estudados.

## 7. Estrutura do Repositório

```text
Sphingobium_PCP_Degradation/
│
├── data/
│   ├── sequences/
│   ├── blast_results/
│   └── structures/
│
├── notebooks/
│   ├── pcpB_analysis.ipynb
│   ├── pcpD_analysis.ipynb
│   ├── pcpC_analysis.ipynb
│   ├── pcpE_analysis.ipynb
│   └── comparative_analysis.ipynb
│
├── scripts/
│
├── results/
│
├── figures/
│
├── README.md
├── requirements.txt
└── references.md
```

## 8. Organização do Grupo

O projeto é desenvolvido por um grupo de quatro elementos, com a seguinte distribuição de responsabilidades:

- **Elemento 1:** análise do gene pcpB.
- **Elemento 2:** análise do gene pcpD.
- **Elemento 3:** análise do gene pcpC.
- **Elemento 4:** análise do gene pcpE.

A análise comparativa e a interpretação global dos resultados serão realizadas em conjunto.

## 9. Referências Bibliográficas

### Artigos científicos

- Copley, S. D. et al. (2012). *The Whole Genome Sequence of Sphingobium chlorophenolicum L-1: Insights into the Evolution of the Pentachlorophenol Degradation Pathway*. Genome Biology and Evolution, 4(2), 184–198.
  https://doi.org/10.1093/gbe/evr137

### Bases de dados e recursos

- NCBI: https://www.ncbi.nlm.nih.gov/
- UniProt: https://www.uniprot.org/
- InterPro: https://www.ebi.ac.uk/interpro/
- Protein Data Bank: https://www.rcsb.org/
- AlphaFold: https://alphafold.ebi.ac.uk/
- ATCC: https://www.atcc.org/

As referências adicionais utilizadas durante o desenvolvimento do projeto serão registadas no ficheiro `references.md`.

## 10. Créditos

O trabalho será desenvolvido pelos quatro elementos do grupo, com responsabilidades individuais na análise dos genes selecionados e colaboração conjunta na integração e interpretação dos resultados.

As ferramentas de inteligência artificial utilizadas como apoio à investigação, programação e documentação serão identificadas, de acordo com as orientações da unidade curricular.

---

**Unidade Curricular:** Laboratórios de Bioinformática

**Ano Letivo:** 2026/2027
