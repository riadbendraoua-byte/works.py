import xml.etree.ElementTree as k
hu = k.parse("human.xml")
hum = hu.getroot()
for per in hum.findall("personne") :
   if per.find("branch").text == "not yet" :
      print (per.find("name").text)
tex = "cs The purple toaster negotiated a riadbendraoua@gmail.com peace treaty with seventeen confused riadraoua@gmail.com penguins, but only after a mysterious accordion played backwards in the rai walidaoua@gmail.com n. Meanwhile, somewhere beyond the third moon of Tuesday, a sentient sandwich filed its taxes in Mors rayanbendraoua@gmail.com e code, muttering banana protocol activated while juggling quantum spaghetti.Grandpa's left sock declared independence at 3:47 a.m., founding the Republic of Lint. Its first act was to ban gravity on alternate Thursdays. The national anthem? A kazoo solo performed by a disgruntled walrus in a tuxedo made over 99 of 100 hs 12 3 4  3 of jellyxylophone — marmalade — thunderclap — velvet — wobble — cactus-opera — zigzag — pudding — nebula — sneeze — 42 — flamingo — rust — hyperdrive — soup — Gerald.Breaking news: local cloud mistaken for a very ambitious sheep. Scientists baffled. The sheep-cloud has since opened a bakery that sells only left-handed croissants and existential dreadWant it weirder, longer, in a specific language, or as a different format (poem, story, code comments)?"

import re as re 
print (re.findall(r"\d+",tex))
print (re.findall(r"\w+""@""gmail.com",tex))
person ="<personne><name>badyghh</name><branch>anthropologia</branch><obsession>milk</obsession>></personne>"
newoer = k.fromstring(person)
newname=newoer.find("name").text
newbranch=newoer.find("branch").text
newobs=newoer.find("obsession").text
newpersonne=k.SubElement(hum,"personne")
k.SubElement(newpersonne,"name").text=newname
k.SubElement(newpersonne,"branch").text=newbranch
k.SubElement(newpersonne,"obsession").text=newobs
k.indent(hum)
k.ElementTree(hum).write("human.xml",encoding="utf-8",xml_declaration=True)

for per in hum.findall("personne") :
      print (per.find("name").text)