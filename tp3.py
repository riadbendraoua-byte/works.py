import xml.etree.ElementTree as et
import re 
tree = et.parse("tp3.xml")
etudiants = tree.getroot()
nom = str(input("donne nom"))
datedenaissance = str(input("datedenaissance"))
while re.fullmatch(r"\b\d{2}/\d{2}/\d{4}\b",datedenaissance)is None:
    datedenaissance = str(input("entree dd/mm/yyyy"))
branch = str(input("te spcialite"))
etudiant=et.SubElement(etudiants,"etudiant",id=nom+datedenaissance)
et.SubElement(etudiant,"name").text=nom
et.SubElement(etudiant,"datedenaissance").text=datedenaissance
et.SubElement(etudiant,"branch").text=branch
et.indent(etudiants)
et.ElementTree(etudiants).write("tp3.xml",encoding="utf-8")