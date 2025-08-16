from supabase import create_client
import datetime
import json

# 🔁 Substitua pelas suas credenciais do Supabase
SUPABASE_URL = "https://qofmhynswrxeewdfjxcs.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFvZm1oeW5zd3J4ZWV3ZGZqeGNzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTUzNTgxODQsImV4cCI6MjA3MDkzNDE4NH0.4eW6PPpmv503-1OyGAb40fW7nqQGol6_scvWVSiBdK4"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def salvar_interacao(tema, tipo, dados):
    try:
        registro = {
            "tema": tema,
            "tipo": tipo,
            "dados": str(dados),  # converte para string para salvar json/texto
            "timestamp": datetime.datetime.utcnow().isoformat()
        }
        response = supabase.table("interacoes").insert(registro).execute()
        if response.status_code != 201:
            print(f"Erro ao salvar interação: {response.data}")
    except Exception as e:
        print(f"Erro ao salvar interação: {e}")
