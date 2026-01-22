from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import re
import ClassName
import json
import pprint as pp
import time 
pathlink = []
datajson = []
pathclean=[]
Baseurl = "https://www.regionreunion.com/"
searchterm = "environnement"
includeKeyword = ["article","actualite",searchterm]
excludeKeyword = ["spip.php"]
index = 0
options = Options()
driver = webdriver.Chrome(options=options)

def keywordinlink (link):
    for key in includeKeyword:
        if key in link :
            return True
    return False

def keyword_not_in_link (link):
    for key in excludeKeyword:
        if key in link :
            return False
    return True 
    
def searchpath(searchterm,index=0):
    url = 'https://www.regionreunion.com/spip.php?page=recherche&recherche='+searchterm+'&debut_articles_recherche='+str(index)+'#pagination_articles_recherche'
    print(url) 
    name = re.split(r'[/.-]+',url)
    City=ClassName.nameVerif(name)
    print(City) 
    driver.get(url)
    soup = BeautifulSoup(driver.page_source,"html5lib")
    link = soup.find_all("a")
    href = [x.get("href","") for x in link]
    href_filtered = list(filter(keywordinlink,href))
    href_refiltered = list(filter(keyword_not_in_link,href_filtered))
    join_url = [Baseurl+x for x in href_refiltered]
    return join_url
x= searchpath(searchterm)
pp.pprint(x)

def request_path(url):
    for join_url in url:
        time.sleep(25)
        driver.get(join_url)
        soup = BeautifulSoup(driver.page_source,"html5lib")
        title_article = soup.find("h1")
        article = soup.find("div",class_="container")
        data = {
        "City" : "Region Reunion",
        "Title" : str(title_article).replace("\n","").replace("\t",""),
        "Article" : str(article).replace("\n","").replace("\t","") 
        }
        datajson.append(data)
        time.sleep(10)
    return datajson

for x in range(0,20,10):
    request_path(searchpath(searchterm,x))
    time.sleep(10)

#    driver.get(link)
#    soup = BeautifulSoup(driver.page_source,"html5lib")
#    for script in soup.find_all("script"):
#        script.decompose()
#    titre = soup.find("h1")
#    nameclass = ClassName.ClassName(City)
#    article= soup.find("div",class_="container")
#    data = {
#        "City" : City,
#        "Title" : str(titre).replace("\n","").replace("\t",""),
#        "Article" : str(article).replace("\n","").replace("\t","") 
#        }
#    print(data)
#    datajson.append(data)         
#else:
#    print("Error") 
#with open("Comuneco.json","w",encoding="utf-8") as f:
#    json_= json.dump(datajson,f,indent=4,ensure_ascii=False) 