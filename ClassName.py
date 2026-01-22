import re
def ClassName(city):
    if city == "Saintlouis":
        return "com-content-article__body"
    elif city == "Saintdenis":
        return "bg-white border border-top-0 p-4"


def nameVerif(name):
        for city in name :
            match =  re.match("saint",city) 
            if match and len(city) > 5 :
                City = city.capitalize()
                return City
            else:
                None