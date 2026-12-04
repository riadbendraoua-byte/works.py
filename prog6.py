import re 
T = "La note de l'étudiant est 15 sur 20."
motif = r"\d{2}"
resultat = re.findall(motif, T)
if resultat:
    print("Note trouvée :", resultat)
else:
    print("Aucune note trouvée.")
tt = "the book is so booker then booket of topbook, i have elitebook"
print (re.findall(r"book",tt))
print (re.findall(r"\bbook\b",tt))
print (re.findall(r"\bw+\b{4}",tt))