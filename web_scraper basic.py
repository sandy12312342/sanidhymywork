from bs4 import BeautifulSoup
import requests
URL="https://mail.google.com/mail/u/1/#search/sitting"
headers = {"User-Agent": "Mozilla/5.0 (compatible; my-scraper/1.0)"}
resp=requests.get(URL,headers=headers,timeout=10)
resp.raise_for_status()
soup=BeautifulSoup(resp.text,"html.parser")
headlines=[]
for h in soup.find_all() :
    text=h.get_text(strip="true")
    if text :
        headlines.append(text)
for i, h in enumerate(headlines, 1):
    print(i, h)