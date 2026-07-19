from bs4 import BeautifulSoup
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    response = requests.get("https://www.climatempo.com.br/", headers=headers)
    response.raise_for_status()  # Verifica se a requisição foi bem-sucedida
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Exemplo genérico (ajuste conforme a estrutura atual do site)
    temperatura = soup.find("span", class_="_-block -margin-b-5 -gray")  # Atualize a classe aqui!
    
    if temperatura:
        print(f"Temperatura atual: {temperatura.get_text(strip=True)}")
    else:
        print("Elemento não encontrado. Verifique a classe ou o HTML.")
        
except requests.exceptions.RequestException as e:
    print(f"Erro na requisição: {e}")