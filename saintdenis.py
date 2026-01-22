import requests #bbl Request pour faire une requete 
from bs4 import BeautifulSoup # Pour parser du html 
import json
import re
import ClassName
pathlink = []
datajson = []
pathclean=[]
index = 0
Baseurl = "https://www.saintdenis.re/"
url = "https://www.saintdenis.re/?page=recherche&recherche=environnement"

while index <=50 : 
    url="https://www.saintdenis.re/?page=recherche&recherche=environnement&debut_articles="+str(index)+"#pagination_articles"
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
        link = str(soup.find_all("div",class_="col-lg-6")).split()
        for ref in link :
            match =  re.match("href=",ref)
            if match :  #Recuperation uniquement des lien vers les autres page qui nous interesse
                path= ref.split("\"")[1]
                pathjoin = Baseurl+path
                print(path)
                pathlink.append(pathjoin)
            else:
                None
    pathclean = list(set(pathlink))
    index += 10

for link in pathclean :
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