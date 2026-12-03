#exo 1
maill = {"val":1,"next":None}
print("riad")
def recherch (k,l):
    p=l
    while p != None :
        if p["val"] == k :
            return True
        else :
            p = p["next"]
    return False
m={"val":1,"next":None}
n={"val":0,"next":m}
k = {"val":13,"next":n}
l = {"val":12,"next":k}
j={"val":1,"next":l}
print (recherch(1,j))
def recherchi (k,l):
    p=l
    v=0
    while p != None :
        if p["val"] == k :
            yield v
        p=p["next"]
        v+=1
g=recherchi(13,j)
try :
    for i in range (0,1000):
        print (next(g))
except StopIteration:
        print ("fin ")

#exo 2
def affival (l):
    p=l
    v=0
    while p != None :
        print (p.val)
        p=p.next
        v+=1
class maillon :
    def __init__(self,val,next):
        self.val=val
        self.next=next
m4 =maillon(15,None)
m3=maillon (14,m4)
m2= maillon(13,m3)
m1 = maillon(12,m2)
affival(m1)
def parcourir (h):
    tmp = h 
    while h != None :
        yield h.val 
        h = h.next
        
def num (h):
    v=0
    p=h
    while p!=None:
        v+=1
        p=p.next
    return v
io = parcourir(m1)
try:
    for i in range (0,10):
        print (next(io))
except StopIteration:
    print ("fin")
connexions = [
    "192.168.23.11-ok",
    "181.18.23.12-ok",
    "233.18.3.1-eurrer",
    "13.168.29.91-ok",
    "12.3.4.11-eurrer",
]
for i in range (len(connexions)):
    print (connexions[i])
print ("===============================================")
v=0
for  i in range (len(connexions)):
    if "ok" in connexions[i]:
        v+=1
print (v)
for i in range (len(connexions)):
    print ("connexion",i,"est",end=":")
    if "ok" in connexions[i]:
        print("reussite")
    else:
        print("echec")
with open ("log.txt","r",encoding="utf-8") as po:
    for i in po :
        if "succes" in i or "world" in i:
            print (i.strip())
from tp6 import add
print (add(5,6))
import sys
print(sys.platform)
print (sys.path)
print (sys.version)
print(sys.argv)