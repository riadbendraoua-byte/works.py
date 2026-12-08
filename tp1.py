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
    v=0
    p=l
    while p is not None :
        v+=1
        if p["val"] == k :
            yield v
            p=p["next"]
            return -1
g=recherchi(9,j)
print (next(g))
print (next(g))
#exo 2
