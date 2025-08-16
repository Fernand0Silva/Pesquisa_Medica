# utils/insights.py
def gerar_gap(tema):
    if "diabetes" in tema.lower():
        return "Falta de soluções baseadas em IA para monitoramento contínuo de glicemia."
    elif "covid" in tema.lower():
        return "Poucas soluções de reabilitação para sequelas de COVID longa."
    else:
        return "Explore mais profundamente esse tema para encontrar oportunidades."

