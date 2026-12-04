import xml.etree.ElementTree as et
tree = et.parse("employe.xml")
utilisateurs = tree.getroot()
def adduser (id,name,adr,ser,date,statut):
    utilisateur = et.SubElement(utilisateurs,"utilisateur")
    et.SubElement(utilisateur,"identifient").text=id
    et.SubElement(utilisateur,"name").text=name
    et.SubElement(utilisateur,"adresseelec").text=adr
    et.SubElement(utilisateur,"service").text=ser
    et.SubElement(utilisateur,"datedecrea").text=date
    et.SubElement(utilisateur,"statut").text=statut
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
    for i in range(0,len(l)):
        for j in range (i+1,len(l)-i):
            print (i,j,len(l))
            if l[i]==l[j]:
                l.remove(l[j])
    return len (l)

print (numberadrs())