import re
import firewall
text="la cyber securite protege les systems informatiques un mot de pass doit contenair 8 characteres exp : asd20262025 email:univ.oran1@gmail.com @ip :74.26.143.25 \.;/@ip2:172.16.0.25  "

x=re.findall(r"\d+ ",text)

print(x)
