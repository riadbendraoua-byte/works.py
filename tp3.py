import xml.etree.ElementTree as et
ets = et.Element("etudiants")
ett = et.SubElement(ets,"etudiant",matricule="37442418",id="1")
et.SubElement(ett,"nom").text = "bendraoua"
et.SubElement(ett,"prenom").text="mohamed riad"
et.SubElement(ett,"specialite").text="cyber security"
ett2 = et.SubElement(ets,"etudiant",matricule="24359875",id="2")
et.SubElement(ett2,"nom").text="ronaldo"
et.SubElement(ett2,"prenom").text="cristiano"
et.SubElement(ett2,"specialite").text="artificiel intelligence"
ett.set("valeuer","20/200")
ett2.set("valeur","02029")
et.indent(ets)
et.ElementTree(ets).write("etudiants.xml",encoding="utf-8",xml_declaration=True)
etus = et.parse("etudiants.xml")
root = etus.getroot()
for etuden in root :
    if etuden.find("specialite").text == "cyber security":
        print ("id :",etuden.get("id"),"nom :",etuden.find("nom").text,"prenom",etuden.find("prenom").text,"specialite",etuden.find("specialite").text)