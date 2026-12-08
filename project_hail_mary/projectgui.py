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
from tkinter import ttk
bgc = "#14213d"
window = tk.Tk()
window.title("application de gestion des comptes de system informatique")
window.geometry("1600x1000")
window.configure(bg=bgc)
frame1 = tk.Frame(window,bg="black")#menu
frame2 = tk.Frame(window)#mili
frame3 = tk.Frame(window)#bottom
frame1.pack(fill="x",ipadx="200",ipady="50")
frame2.pack(expand=True,pady=20,side="top")
frame3.pack()
lab1 = tk.Label(frame1,text="menu",bg="black",fg="white",font=("Google Sans",20))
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
    tk.Label(frame3,text="les utilisateurs :",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
    for per in l :
            texti = f"utlisateur : {per.name} se identifient : {per.id} travaille dans le service {per.service} creer ce compte le {per.datedecrea} ce statut {per.statut}"
            tk.Label(frame3,text=texti,bg=bgc,fg=forbutt,font=("Google Sans",14)).pack(side="top",pady=(0,20),fill="both")
    tk.Label(frame3,text="cest tout",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,200))

def rechercherid ():
    viderframe(frame3)
    tk.Label(frame3,text="recherch par identifient :",font=("Google Sans",30),bg=bgc,fg=forbutt).pack(pady=(0,20))
    def valid ():
        idk = ent.get()
        viderframe(frame3)
        tk.Label(frame3,text="resultat de rechrech :",font=("Google Sans",30),bg=bgc,fg=forbutt).pack(pady=(0,100))
        for per in l :
            if per.id == str(idk) :
                texti = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
                tk.Label(frame3,text=texti,fg=forbutt,bg=bgc,font=("Google Sans",14)).pack(pady=(0,20))
        tk.Label(frame3,text="cest tout",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,200))
    tk.Label(frame3,bg=bgc,font=("Google Sans",14),fg=forbutt,text="donne un id").pack(pady=(0,20))
    ent=tk.Entry(frame3,width=30)
    ent.pack(fill="both",side="top",pady=(0,10))
    tk.Button(frame3,bg=futc,fg=forbutt,font=("Google Sans",14),activebackground=butc,activeforeground=forbutt,text="valider",command=valid).pack(pady=(0,250))
        
def recherchservice ():
        viderframe(frame3)
        tk.Label(frame3,text="recherch par service :",font=("Google Sans",30),bg=bgc,fg=forbutt).pack(pady=(0,20))
        service = tk.StringVar(value="informatique")
        tk.Radiobutton(frame3,text="informatique",bg=bgc,font=("Google Sans",14),fg=forbutt,activeforeground=forbutt,highlightthickness=0,bd=0,activebackground=bgc,border=None,variable=service,value="informatique").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="comptabilite",bg=bgc,font=("Google Sans",14),fg=forbutt,activeforeground=forbutt,highlightthickness=0,bd=0,activebackground=bgc,variable=service,value="comptabilite").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="ressource humain",bg=bgc,font=("Google Sans",14),fg=forbutt,activeforeground=forbutt,highlightthickness=0,bd=0,activebackground=bgc,variable=service,value="ressorchumain").pack(pady=(0,0),anchor="w")
        tk.Radiobutton(frame3,text="adminstration",bg=bgc,font=("Google Sans",14),fg=forbutt,activeforeground=forbutt,highlightthickness=0,bd=0,activebackground=bgc,variable=service,value="admenistration").pack(pady=(0,100),anchor="w")
        def valid ():
             viderframe(frame3)
             vleur = service.get()
             tk.Label(frame3,text="resultat de recherch :",font=("Google Sans",30),bg=bgc,fg=forbutt).pack(pady=(0,20))
             for per in l :
                  if per.service == vleur :
                       texti = f"name {per.name} et se identifient est {per.id}"
                       tk.Label(frame3,text=texti,bg=bgc,font=("Google Sans",14),fg=forbutt).pack(pady=(0,20))
             tk.Label(frame3,text="cest tout",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,200))
        tk.Button(frame3,text="recherche",bg=futc,font=("Google Sans",14),fg=forbutt,activebackground=butc,activeforeground=forbutt,command=valid).pack(pady=(0,100))
def affichbloc ():
    viderframe(frame3)
    for per in l :
         if per.statut == "bloques":
            textio = f"name {per.name} id {per.id} service {per.service} date de creation {per.datedecrea}statut {per.statut}"
            tk.Label(frame3,text=textio,bg=bgc,fg=forbutt,font=("Google Sans",14)).pack(side="top",pady=(0,150),fill="both")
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
            elif per.service== "administration":
                a=a+1
    nums = [i,c,hr,a]
    return nums
def numberactive ():
    s=0 
    for per in l :
              if per.statut=="active":
                   s=s+1
    return s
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
     tk.Label(frame3,text="statistques :",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des utilisateurs de service informatique est :{liu[0]}",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des utilisateurs de service comptabilite est :{liu[1]}",bg=bgc,font=("Google Sans",14),fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des utilisateurs de service ressources humain est :{liu[2]}",bg=bgc,font=("Google Sans",14),fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des utilisateurs de service administration est :{liu[3]}",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre total des utilisateurs est : {numberdeutil()}",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des utilisateurs active est :{numberactive()}",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,20))
     tk.Label(frame3,text=f"le nombre des adresses electronics differente est :{numberofdeffadress()}",font=("Google Sans",14),bg=bgc,fg=forbutt).pack(pady=(0,100))
def changestatut ():
    def valid():
        ident = str(ent.get())
        stat = comb.get()
        for per in l:
            if per.id == ident:
                per.statut = stat
        viderframe(frame3)
        tk.Label(frame3, text="procedure terminer , clicker sur button sauvegarder pour sauvgarder dans xml",bg=bgc,font=("Google Sans",14),fg=forbutt).pack(pady=(0, 250))
    viderframe(frame3)
    tk.Label(frame3,text="changement du statut :",bg=bgc,fg=forbutt,font=("Google Sans",30)).grid(row=0,column=0,columnspan=2,pady=(0,50))
    comb = tk.StringVar()
    combo = ttk.Combobox(frame3,textvariable=comb,font=("Google Sans",14),state="readonly",values=["active","disactive","bloques"])
    combo.current(0)
    tk.Label(frame3,text="detect le statut",font=("Google Sans",14),bg=bgc,fg=forbutt).grid(row=1,column=0,sticky="w",padx=10)
    tk.Label(frame3,text="entree le identifient",font=("Google Sans",14),bg=bgc,fg=forbutt).grid(row=1,column=1,sticky="w",padx=10)
    combo.grid(row=2,column=0,padx=10,pady=5,sticky="ew")
    ent = tk.Entry(frame3,font=("Google Sans",14),width="30")
    ent.grid(row=2,column=1,padx=10,pady=5,sticky="ew")
    tk.Button(frame3,text="valider",bg=futc,font=("Google Sans",14),activeforeground=forbutt,activebackground=butc,command=valid,fg=forbutt).grid(row=3,column=0,columnspan=2,pady=(5,250))

def sauvegarder ():
     viderframe(frame3)
     for per in l :
          for pert in utilisateurs:
               if per.id == pert.find("identifient").text :
                    pert.find("name").text=per.name
                    pert.find("service").text=per.service
                    pert.find("adresseelec").text=per.adresseelec
                    pert.find("statut").text=per.statut
     et.indent(utilisateurs)
     et.ElementTree(utilisateurs).write("employe.xml",encoding="utf-8")
     tk.Label(frame3,font=("Google Sans",14),text="les changement sont effuctuer succevement aux xml , clicker quitter our quitter ou limport quelle button ",bg=bgc,fg=forbutt).pack(pady=(0,250))
butc="#d94f1a"
futc="#f97316"
forbutt = "#f6f3ec"
butt1=tk.Button(frame2,text="afficher les utilisateurs",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=afficheusers)
butt2 =tk.Button(frame2,text="rechrcher par id",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=rechercherid)
butt3 =tk.Button(frame2,text="rechrcher par services",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=recherchservice)
butt4 =tk.Button(frame2,text="afficher les comptes bloques",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=affichbloc)
butt5 =tk.Button(frame2,text="afficher les statistiques",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=statics)
butt6 =tk.Button(frame2,text="modifier le statut dun compte",font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground=butc,bg=futc,relief="flat",command=changestatut)
butt7 =tk.Button(frame2,text="sauvegarder",bg=futc,font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground="green",relief="flat",command=sauvegarder)
butt8 =tk.Button(frame2,text="quitter",bg=futc,font=("Google Sans",14),activeforeground=forbutt,fg=forbutt,activebackground="red",command=window.destroy,relief="flat")
frame3.configure(bg=bgc)
butt1.grid(row=0,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt2.grid(row=0,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt3.grid(row=1,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt4.grid(row=1,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt5.grid(row=2,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt6.grid(row=2,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
butt7.grid(row=3,column=0,ipadx="90",ipady="40",sticky="w,e,n,s")
butt8.grid(row=3,column=1,ipadx="90",ipady="40",sticky="w,e,n,s")
window.mainloop()