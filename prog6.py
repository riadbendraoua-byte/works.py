import re 
T = "La note de l'étudiant est 15 sur 20."
motif = r"\d{2}"
resultat = re.findall(motif, T)
if resultat:
    print("Note trouvée :", resultat)
else:
    print("Aucune note trouvée.")
tt = "the book is so booker then booket 292.101.191.010 of walid@gmail.com qwesdgfuaojsg@gmail.com topbook,192.62.01.9 i have elitebook"
print (re.findall(r"book",tt))
print (re.findall(r"\bbook\b",tt))
print (re.findall(r"\b[a-z]{1,10}@gmail.com\b",tt))
print (re.findall(r"\b\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}\b",tt))