import requests

def fetch_data():
    api_url = "https://api.coingecko.com/api/v3/coins/bitcoin/history?date=29-11-2026&x_cg_demo_api_key=CG-e3WYAZZLrTaCga94FEU85t3v"
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        payload = response.json()
        return(payload["market_data"])
    except requests.exceptions.RequestException as e:
        print(f"error fetching data {e}")
        raise
if __name__=="__main__":
    fetch_data()
