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
Baseurl = "https://www.saintleu.re/"
searchterm = "environnement"
includeKeyword = ["article","actualite",searchterm]
excludeKeyword = ["spip.php"]
index = 0
options = Options()
driver = webdriver.ChromiumEdge(options=options)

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
    url = 'https://www.saintleu.re/?s='+searchterm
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
    return list(set(join_url))

x=searchpath(searchterm)
pp.pprint(x)

def request_path(url):
    for join_url in url:
        driver.get(join_url)
        soup = BeautifulSoup(driver.page_source,"html5lib")
        title_article = soup.find("div",class_="col-lg-post-border")
        if soup.find("div",class_="col-lg-post-border") == None: 
            title_article = None
        else :
            title_article =  soup.find("div",class_="col-lg-post-border").text
        if soup.find("article") == None:
            article = None
        else: 
            article = soup.find("article").text
        data = {
        "Url": join_url,
        "City" : "Saint-Leu",
        "Title" : str(title_article).replace("\n","").replace("\t",""),
        "Article" : str(article).replace("\n","").replace("\t","") 
        }
        datajson.append(data)

    return datajson

request_path(searchpath(searchterm,x))

with open("Comuneco.json","w",encoding="utf-8") as f:
    json_= json.dump(datajson,f,indent=4,ensure_ascii=False) 