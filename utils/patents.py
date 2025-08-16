# utils/patents.py
import requests

def buscar_patentes(tema, max_results=5):
    url = "https://api.patentsview.org/patents/query"
    query = {
        "q": {"_text_any": {"patent_title": tema}},
        "f": ["patent_title", "patent_number", "patent_date"],
        "o": {"per_page": max_results}
    }

    try:
        response = requests.post(url, json=query)
        response.raise_for_status()  # Levanta erro se status != 200
        dados = response.json()

        resultados = []
        for p in dados.get("patents", []):
            resultados.append({
                "Número": p.get("patent_number", "N/A"),
                "Título": p.get("patent_title", "Sem título"),
                "Data": p.get("patent_date", "Data desconhecida")
            })

        return resultados

    except requests.exceptions.RequestException as e:
        print(f"[ERRO] Falha na requisição da API de patentes: {e}")
        return [{"Número": "", "Título": "Erro ao buscar patentes", "Data": ""}]
