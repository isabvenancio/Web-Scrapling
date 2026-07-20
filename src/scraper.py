import requests
from bs4 import BeautifulSoup

URL = "https://www.timeanddate.com/weather/"


def get_soup():
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/138.0 Safari/537.36"
        )
    }

    response = requests.get(URL, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Erro ao acessar o site: {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")

    return soup


def main():
    soup = get_soup()

    print("Título da página:")
    print(soup.title.text)


if __name__ == "__main__":
    main()