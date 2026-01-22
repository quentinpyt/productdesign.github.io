import requests #bbl Request pour faire une requete 
from bs4 import BeautifulSoup # Pour parser du html 
import json
import re
import ClassName
pathlink = []
datajson = []
Baseurl = "https://saintlouis.re"
url = "https://saintlouis.re/mob-search2-modid-124?searchword=environnement&searchphrase=all"

name = re.split(r'[/.-]+',url)
City=ClassName.nameVerif(name)
#print(name) 
requet = requests.get(url)
requet.encoding = "utf-8"#encode automatiquement
if requet.status_code == 200: #La requete vas toujour envoyer 200 si page trouver 
    html = requet.text # Recupere uniquement les text de la requete 
    soup = BeautifulSoup(html,"html5lib")
    for script in soup.find_all("script"):
        script.decompose()
    link = str(soup.find_all("a")).split()
    for ref in link :
        match =  re.match("href=\"/",ref)
        if match and len(ref.split('/')) > 2:  #Recuperation uniquement des lien vers les autres page qui nous interesse
            path= ref.split("\"")[1]
            pathjoin = Baseurl+path
            pathlink.append(pathjoin)
        else:
            None
    for link in pathlink :
        requet = requests.get(link)
        requet.encoding = "utf-8"#encode automatiquement
        if requet.status_code == 200: #La requete vas toujour envoyer 200 si page trouver 
            html = requet.text # Recupere uniquement les text de la requete 
            soup = BeautifulSoup(html,"html5lib")
            for script in soup.find_all("script"):
                script.decompose()
            titre = soup.find("h1").text
            nameclass = ClassName.ClassName(City)
            article= soup.find("div",class_=nameclass).text
            data = {
                "Url": link,
                "City" : City,
                "Title" : str(titre).replace("\n","").replace("\t",""),
                "Article" : str(article).replace("\n","").replace("\t","") 
                }
            datajson.append(data)  
        else:
            print("Error")        
else:
    print("Error") 
with open("Comuneco.json","w",encoding="utf-8") as f:
    json_= json.dump(datajson,f,indent=4,ensure_ascii=False)  