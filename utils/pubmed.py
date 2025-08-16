# utils/pubmed.py
from Bio import Entrez

def buscar_artigos(tema, max_results=5):
    Entrez.email = "seu-email@exemplo.com"
    handle = Entrez.esearch(db="pubmed", term=tema, retmax=max_results)
    record = Entrez.read(handle)
    ids = record["IdList"]

    artigos = []
    if ids:
        summaries = Entrez.esummary(db="pubmed", id=",".join(ids))
        summary_records = Entrez.read(summaries)
        for item in summary_records:
            artigos.append({
                "Título": item["Title"],
                "Data": item["PubDate"],
                "Fonte": "PubMed"
            })

    return artigos
