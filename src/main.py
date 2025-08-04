import requests
from bs4 import BeautifulSoup
url='https://learn.informatiquesanscomplexe.com/'
response=requests.get(url)
if response.status_code==200:
    soup=BeautifulSoup(response.text,'html.parser')
    articles=soup.find_all('h1')
    for article in articles :
        span=article.get_text()
        print(span)
else:
    print("erreur")