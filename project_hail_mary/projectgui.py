class utilisateur :
    def __init__(self,id,name,adresseelc,service,datedecrea,statut):
        self.id=id
        self.name=name
        self.adresseelec=adresseelc
        self.service=service
        self.datedecrea=datedecrea
        self.statut=statut
import xml.etree.ElementTree as et
import tkinter as tk 
window = tk.Tk()
window.title("application de gestion des comptes de system informatique")
window.geometry("1600x1000")
frame1 = tk.Frame(window,bg="black")#menu
frame2 = tk.Frame(window)#mili
frame3 = tk.Frame(window)#bottom
frame1.pack(fill="x",ipadx="100",ipady="50")
frame2.pack(expand=True,pady=20,side="top")
frame3.pack()
lab1 = tk.Label(frame1,text="menu",bg="black",fg="white",font=("Arial",20))
lab1.pack(expand=True)

tree=et.parse("employe.xml")
utilisateurs = tree.getroot()
def charger ():
    users =[]
    for per in utilisateurs :
        idd=per.find("identifient").text
        nname=per.find("name").text
        addr = per.find("adresseelec").text
        sservice = per.find("service").text
        datee=per.find("datedecrea").text
        sttatut= per.find("statut").text
        user = utilisateur(idd,nname,addr,sservice,datee,sttatut)
        users.append(user)
    return users
l = charger()
def viderframe (frame):
     for w in frame.winfo_children():
          w.destroy()
def afficheusers ():
    viderframe(frame3)
    for per in l :
         texti = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
         tk.Label(frame3,text=texti,font=("Arial",14)).pack(side="top",pady=(0,150),fill="both")

def rechercherid ():
    viderframe(frame3)
    tk.Label(frame3,text="donne un id").pack()
    ent=tk.Entry(frame3,width=30).pack(fill="both",side="top",pady=(0,10))
    def valid ():
        return ent.get()
    tk.Button(frame3,text="valider",command=valid).pack(pady=(0,350))
    for per in l :
         if per.id == valid() :
               texti = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
               tk.Label(frame3,text=texti,font=("Arial",14)).pack(side="top",pady=(0,150),fill="both")
def valid ():
     return ent.get()
def recherchservice (service):
    for per in l :
        if per.service == service :
            print ("name ",per.name,end="|")
            print ("with id :",per.id,end="|")
            print ("and his adresse :",per.adresseelec,end="|")
            print("the user is ",per.statut,"join the work in ",per.datedecrea)      
def affichbloc ():
    for per in l :
        if per.statut == "bloque":
              f"name {per.name} with id :{per.id},and his adresse :{per.adresseelec},the user is {per.statut},inper.servicejoin the work in {per.datedecrea}"
def numberdeutil ():
    return len (l)
def numbyser ():
    a=0 
    i=0
    hr=0
    c=0
    for per in l :
            if per.service == "informatique":
                i=i+1
            elif per.service == "ressource humain":
                hr =hr+1
            elif per.service == "comptabilite":
                c=c+1
            elif per.service== "adminstration":
                a=a+1
    nums = [i,c,hr,a]
    return nums
def numberactive ():
    s=0 
    for per in l :
              if per.statut=="active":
                   s=s+1
    return("number of active users",s)
def numberofdeffadress ():
     lis = []
     i={}
     for per in utilisateurs :
            lis.append(per.find("adresseelec").text)
     i=set(lis)
     return len(i)
def statics ():
     liu = numbyser()
     return f"nombre total dutilisateur {numberdeutil()}et le nombre par service est informatique : {liu[0]}comptabilite {liu[1]} ressources humain {liu[2]} et adminisration {liu[3]} et {numberactive()} et le nombre des emails defferents {numberofdeffadress()}"
def changestatut (id,dess):
    for per in l :
        if per.id == id :
            if dess is None :
                 if per.statut == "active":
                      per.statut = "disactive"
                 elif per.statut == "disactive":
                      per.statut = "active"
                 else :
                      per.statut = "active"
            else :
                 per.statut = dess
def sauvegarder ():
     for per in l :
          for pert in utilisateurs:
               if per.id == pert.find("identifient").text :
                    pert.find("name").text=per.name
                    pert.find("service").text=per.service
                    pert.find("adresseelec").text=per.adresseelec
                    pert.find("statut").text=per.statut
     et.indent(utilisateurs)
     et.ElementTree(utilisateurs).write("employe.xml",encoding="utf-8")
changestatut("202437442418","active")
sauvegarder()
print (statics())

butt1=tk.Button(frame2,text="afficher les utilisateurs",command=afficheusers)
butt2 =tk.Button(frame2,text="rechrcher par id",command=rechercherid)
butt3 =tk.Button(frame2,text="rechrcher par services",command=recherchservice)
butt4 =tk.Button(frame2,text="afficher les comptes bloques",command=affichbloc)
butt5 =tk.Button(frame2,text="afficher les statistiques",command=statics)
butt6 =tk.Button(frame2,text="modifier le statut dun compte",command=changestatut)
butt7 =tk.Button(frame2,text="suvegarder",command=sauvegarder)
butt8 =tk.Button(frame2,text="quitter")
butt1.grid(row=0,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt2.grid(row=0,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt3.grid(row=1,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt4.grid(row=1,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt5.grid(row=2,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt6.grid(row=2,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt7.grid(row=3,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt8.grid(row=3,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
window.mainloop()

