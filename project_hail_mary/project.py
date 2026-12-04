import xml.etree.ElementTree as et
tree = et.parse("employe.xml")
utilisateurs = tree.getroot()
def addu (id,name,adr,ser,date,statut):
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
def affichser (ser):
    for per in utilisateurs :
        if per.find("service").text == ser :
             print ("name ",per.find("name").text,end="|")
             print ("with id :",per.find("identifient").text,end="|")
             print ("and his adresse :",per.find("adresseelec").text,end="|")
             print("the user is ",per.find("statut").text,"join the work in ",per.find("datedecrea").text)      
print (affichser("microsoftsecuriteteam"))
def nbru ():
    v=0
    for i in utilisateurs :
        v=v+1
    return (v)
