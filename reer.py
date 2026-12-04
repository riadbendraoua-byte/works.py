text = "Server log: user_42 connected from 192.168.1.10 at 14:32,then 10.0.0.5 pinged 8.8.8.8 twice. Price: 3.14 dollars, version 2.7.18,fake IP 999.999.999.999 and 1.2.3 (incomplete). Backup at 172.16.254.1!!Call 0550-123-45or visit 127.0.0.1."
import re 
print (re.search(r"user",text))
ix=0
for i in re.finditer(r"\b\d{3}\b",text):
    ix=ix+1
    print(i.group())
    print (i.span())
print (ix)
textw=re.sub(r"\b\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}\b","IP adress",text)
print (textw)