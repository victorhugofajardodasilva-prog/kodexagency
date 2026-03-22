import requests
import csv
import time
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# CONFIGURAÇÕES — altere aqui para mudar a cidade
# ============================================================
API_KEY = os.getenv("GOOGLE_API_KEY")
CIDADE  = "Orlando, FL"
TIPO    = "nail_salon"
ARQUIVO_SAIDA = "leads.csv"
# ============================================================

BASE_URL = "https://maps.googleapis.com/maps/api/place"


def buscar_places(cidade, tipo):
    """Busca lugares via Text Search e retorna todos os resultados paginados."""
    resultados = []
    url = f"{BASE_URL}/textsearch/json"
    params = {
        "query": f"{tipo} in {cidade}",
        "key": API_KEY,
    }

    while True:
        resp = requests.get(url, params=params)
        data = resp.json()

        if data.get("status") not in ("OK", "ZERO_RESULTS"):
            print(f"Erro na API: {data.get('status')} — {data.get('error_message', '')}")
            break

        resultados.extend(data.get("results", []))
        print(f"  {len(resultados)} resultados coletados...")

        next_token = data.get("next_page_token")
        if not next_token:
            break

        # Google exige ~2s de espera antes de usar o next_page_token
        time.sleep(2)
        params = {"pagetoken": next_token, "key": API_KEY}

    return resultados


def buscar_detalhes(place_id):
    """Busca telefone e site de um lugar pelo place_id."""
    url = f"{BASE_URL}/details/json"
    params = {
        "place_id": place_id,
        "fields": "name,formatted_phone_number,website",
        "key": API_KEY,
    }
    resp = requests.get(url, params=params)
    data = resp.json()
    result = data.get("result", {})
    return {
        "telefone": result.get("formatted_phone_number", ""),
        "site": result.get("website", ""),
    }


def processar_leads(lugares):
    """Monta lista de leads com todos os campos."""
    leads = []
    total = len(lugares)

    for i, lugar in enumerate(lugares, 1):
        place_id = lugar.get("place_id", "")
        nome     = lugar.get("name", "")
        endereco = lugar.get("formatted_address", "")
        avaliacao = lugar.get("rating", "")
        reviews  = lugar.get("user_ratings_total", "")

        print(f"  [{i}/{total}] Buscando detalhes: {nome}")
        detalhes = buscar_detalhes(place_id)
        site     = detalhes["site"]
        telefone = detalhes["telefone"]

        leads.append({
            "nome": nome,
            "endereco": endereco,
            "telefone": telefone,
            "site": site,
            "tem_site": "sim" if site else "não",
            "avaliacao": avaliacao,
            "reviews": reviews,
        })

        # Evita bater no rate limit da API
        time.sleep(0.3)

    return leads


def exportar_csv(leads, arquivo):
    campos = ["nome", "endereco", "telefone", "site", "tem_site", "avaliacao", "reviews"]
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(leads)
    print(f"\nArquivo salvo: {arquivo} ({len(leads)} leads)")


def main():
    print(f"Buscando '{TIPO}' em {CIDADE}...\n")

    lugares = buscar_places(CIDADE, TIPO)
    if not lugares:
        print("Nenhum resultado encontrado.")
        return

    print(f"\nColetando detalhes de {len(lugares)} estabelecimentos...\n")
    leads = processar_leads(lugares)

    sem_site = sum(1 for l in leads if l["tem_site"] == "não")
    print(f"\nResumo:")
    print(f"  Total de leads:  {len(leads)}")
    print(f"  Sem site:        {sem_site} ({sem_site*100//len(leads)}%)")
    print(f"  Com site:        {len(leads) - sem_site}")

    exportar_csv(leads, ARQUIVO_SAIDA)


if __name__ == "__main__":
    main()
