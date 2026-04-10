import csv
import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"

resposta = requests.get(url)
resposta.encoding = 'utf-8'

if resposta.status_code != 200:
    raise ConnectionError(f'Falha na conexão: status{resposta.status_code}')

print(f"Conexão bem-sucedida!")


soup = BeautifulSoup(resposta.text, 'html.parser')
""" print(soup.title) """


livros_html = soup.find_all('article', class_='product_pod')
print(len(livros_html))


dados_extraidos = []

for livro in livros_html:
    titulo = livro.find('h3').find('a')['title']
    preco = livro.find('p', class_='price_color').text
    dados_extraidos.append({'titulo': titulo, 'preco': preco})

print(dados_extraidos)

with open('relatorio_livros.csv', 'w', newline='', encoding='utf-8') as banco_livros:
    gravador = csv.DictWriter(banco_livros, fieldnames=["titulo", "preco"])
    gravador.writeheader()
    gravador.writerows(dados_extraidos)

    print(f'Relatório CSV gerado com sucesso!')
