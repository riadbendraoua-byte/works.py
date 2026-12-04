import xml.etree.ElementTree as et
tree = et.parse("employe.xml")
utilisateurs = tree.getroot()
class user :
    def __init__(self,id,name,adresse,service,date,statut):
        self.id=id
        self.name=name
        self.adresse=adresse
        self.service=service
        self.date=date
        self.statut=statut
        
def adduser (usr):
    utilisateur = et.SubElement(utilisateurs,"utilisateur")
    et.SubElement(utilisateur,"identifient").text=usr.id
    et.SubElement(utilisateur,"name").text=usr.name
    et.SubElement(utilisateur,"adresseelec").text=usr.name
    et.SubElement(utilisateur,"service").text=usr.service
    et.SubElement(utilisateur,"datedecrea").text=usr.date
    et.SubElement(utilisateur,"statut").text=usr.date
    et.indent(utilisateurs)
    et.ElementTree(utilisateurs).write("employe.xml",encoding="utf-8")
#aficher tout les utilisateur
def afficherusers ():
    for per in utilisateurs :
        print ("name ",per.find("name").text,end="|")
        print ("with id :",per.find("identifient").text,end="|")
        print ("and his adresse :",per.find("adresseelec").text,end="|")
        print("the user is ",per.find("statut").text,"in",per.find("service").text,"join the work in ",per.find("datedecrea").text)
def affichid (id):
    for per in utilisateurs:
        if per.find("id").text == id :
             print ("name ",per.find("name").text,end="|")
             print ("and his adresse :",per.find("adresseelec").text,end="|")
             print("the user is ",per.find("statut").text,"in",per.find("service").text,"join the work in ",per.find("datedecrea").text)
def affichservice (ser):
    for per in utilisateurs :
        if per.find("service").text == ser :
             print ("name ",per.find("name").text,end="|")
             print ("with id :",per.find("identifient").text,end="|")
             print ("and his adresse :",per.find("adresseelec").text,end="|")
             print("the user is ",per.find("statut").text,"join the work in ",per.find("datedecrea").text)      
def numberuser ():
    v=0
    for i in utilisateurs :
        v=v+1
    return (v)
def numberuserser ():
    a=0 
    i=0
    hr=0
    c=0
    for per in utilisateurs :
        if per.find("service").text == "informatique":
            i=i+1
        elif per.find("sevice").text == "ressource humain":
            hr =hr+1
        elif per.find("sevice").text == "comptabilite":
            c=c+1
        elif per.find("sevice").text == "adminstration":
            a=a+1
    nums = {"informarique":i,"comptabilite":c,"ressource humain":hr,"administration":a}
    return nums
            
def numberactive ():
     s=0
     for per in utilisateurs :
          if per.find("statut").text=="active":
               s=s+1
     return("number of active users",s)
def numberadrs ():
    l = []
    for per in utilisateurs :
        l.append(per.find("adresseelec").text)
    i=set(l)
    return len(i)
def modifierstatut (usr,id,statut):
    for per in utilisateurs:
        if per.find("identifient").text == id :
            per.find("statut").text = statut
        et.indent(utilisateurs)
        et.ElementTree(utilisateurs).write("employe.xml",encoding="utf-8")
modifierstatut("20243744","active")
u1 = user ("2993","uus","hdhd","informatique","iwiiw")
adduser(u1)
                                           
