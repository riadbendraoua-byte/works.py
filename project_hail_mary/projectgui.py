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
         tk.Label(frame3,text=texti,font=("Arial",14)).pack(side="top",pady=(0,15),fill="both")

def rechercherid ():
    viderframe(frame3)
   
    def valid ():
        idk = ent.get()
        viderframe(frame3)
        
        for per in l :
            if per.id == str(idk) :
                texti = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
                tk.Label(frame3,text=texti,font=("Arial",14)).pack(pady=(0,100))
    tk.Label(frame3,text="donne un id").pack()
    ent=tk.Entry(frame3,width=30)
    ent.pack(fill="both",side="top",pady=(0,10))
    tk.Button(frame3,text="valider",command=valid).pack(pady=(0,150))
        
def recherchservice ():
        viderframe(frame3)
        service = tk.StringVar(value="informatique")
        tk.Radiobutton(frame3,text="informatique",variable=service,value="informatique").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="comptabilite",variable=service,value="comptabilite").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="ressource humain",variable=service,value="ressorchumain").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="adminstration",variable=service,value="admenistration").pack(pady=(0,100),anchor="w")
        def valid ():
             viderframe(frame3)
             vleur = service.get()
             for per in l :
                  if per.service == vleur :
                       texti = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
                       tk.Label(frame3,text=texti,font=("Arial",14)).pack(pady=(0,100))
        tk.Button(frame3,text="recherche",command=valid).pack(pady=(0,100))
def affichbloc ():
    viderframe(frame3)
    for per in l :
         if per.statut == "bloques":
            textio = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
            tk.Label(frame3,text=textio,font=("Arial",14)).pack(side="top",pady=(0,15),fill="both")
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
     viderframe(frame3)
     liu = numbyser()
     tk.Label(frame3,text="")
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

