import requests
from bs4 import BeautifulSoup

pagina = requests.get("https://quotes.toscrape.com/") # captura o conteúdo da pagina

dados_pagina = BeautifulSoup(pagina.content, 'html.parser') # analisa o conteúdo da página com BeautifulSoup

todas_as_frases = dados_pagina.find_all('div', class_='quote') # captura todas as divs com a classe 'quote'

for div in todas_as_frases:
    texto = div.find('span', class_='text').get_text() # captura o primeiro span com a classe 'text' dentro da div, get_text() extrai o texto puro
    print(texto)
