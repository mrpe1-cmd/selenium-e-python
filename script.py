import requests
from bs4 import BeautifulSoup

url = "https://www.python.org/about/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Exemplo: pegar apenas os parágrafos da página
    paragraphs = soup.find_all("p")

    text_content = "\n\n".join([p.get_text() for p in paragraphs])

    with open("conteudo_extraido.txt", "w", encoding="utf-8") as f:
        f.write(text_content)

    print("Conteúdo extraído e salvo em conteudo_extraido.txt")
else:
    print("Erro ao acessar o site:", response.status_code)
