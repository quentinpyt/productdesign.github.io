import requests #bbl Request pour faire une requete 
from bs4 import BeautifulSoup # Pour parser du html 
import json
import re
import ClassName
pathlink = []
datajson = []
pathclean=[]
index = 0
Baseurl = "https://www.regionreunion.com/"
while index <=50 : 
    url="https://www.regionreunion.com/spip.php?page=recherche&recherche=environnement&debut_articles_recherche="+str(index)+"#pagination_articles_recherche"
    print(url)
    name = re.split(r'[/.-]+',url)
    City=ClassName.nameVerif(name)
    #print(name) 
    requet = requests.get(url)
    print(requet)
    requet.encoding = "utf-8"#encode automatiquement
    if requet.status_code == 200: #La requete vas toujour envoyer 200 si page trouver 
        html = requet.text # Recupere uniquement les text de la requete 
        soup = BeautifulSoup(html,"html5lib")
        print(soup)
        for script in soup.find_all("script"):
            script.decompose()
        link = str(soup.find_all("a")).split()
        for ref in link :
            match =  re.match("href=",ref)
            print(ref)
            if match :  #Recuperation uniquement des lien vers les autres page qui nous interesse
                path= ref.split("\"")[1]
                pathjoin = Baseurl+path
                print(path)
                pathlink.append(pathjoin)
            else:
                None
    pathclean = list(set(pathlink))
    index += 10
print(pathclean)
#for link in pathclean :
#    requet = requests.get(link)
#    requet.encoding = "utf-8"#encode automatiquement
#    if requet.status_code == 200: #La requete vas toujour envoyer 200 si page trouver 
#        html = requet.text # Recupere uniquement les text de la requete 
#        soup = BeautifulSoup(html,"html5lib")
#        for script in soup.find_all("script"):
#            script.decompose()
#        titre = soup.find("h1").text
#        nameclass = ClassName.ClassName(City)
#        article= soup.find("div",class_=nameclass).text
#        data = {
#            "City" : City,
#            "Title" : str(titre).replace("\n","").replace("\t",""),
#            "Article" : str(article).replace("\n","").replace("\t","") 
#            }
#        datajson.append(data)  
#    else:
#        print("Error")        
#else:
#    print("Error") 
#with open("Comuneco.json","w",encoding="utf-8") as f:
#    json_= json.dump(datajson,f,indent=4,ensure_ascii=False)  