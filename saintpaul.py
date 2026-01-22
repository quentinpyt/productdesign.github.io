import requests #bbl Request pour faire une requete 
from bs4 import BeautifulSoup # Pour parser du html 
import json
import re
import ClassName

index = 1
pathlink = []
datajson = []
tabArticle = []

while index <=4 : 
    url="https://www.mairie-saintpaul.re/page/"+str(index)+"/?s=environnement"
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
        link = str(soup.find("ul",id="search_ul")).split()
        for ref in link :
            match =  re.match("href=\"http",ref)
            if match and len(ref.split('/')) > 2:  #Recuperation uniquement des lien vers les autres page qui nous interesse
                path= ref.split("\"")[1]
                pathlink.append(path)
            else:
                None
    index += 1
pathclean = list(set(pathlink))
for link in pathclean :
    requet = requests.get(link)
    requet.encoding = "utf-8"#encode automatiquement
    if requet.status_code == 200: #La requete vas toujour envoyer 200 si page trouver 
        html = requet.text # Recupere uniquement les text de la requete 
        soup = BeautifulSoup(html,"html5lib")
        for script in soup.find_all("script"):
            script.decompose()
        nameclass = ClassName.ClassName(City)
        titre = soup.find("h1").text
        article= soup.find("article")
        parseArticle = BeautifulSoup(str(article),"html5lib")
        takep = parseArticle.find_all("p")
        paraph = [p.get_text(strip=True) for p in takep]
        textArticle = "\n".join(paraph)
        data = {
            "Url": link,
            "City" : City,
            "Title" : str(titre).replace("\n","").replace("\t",""),
            "Article" : str(textArticle).replace("\n","").replace("\t","") 
            }  

        datajson.append(data)
        
    else:
        print("Error")         
else:
    print("Error") 

with open("Comuneco.json","w",encoding="utf-8") as f:
    json_= json.dump(datajson,f,indent=4,ensure_ascii=False)   