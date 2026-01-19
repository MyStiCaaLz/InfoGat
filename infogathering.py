
import os
import urllib.request
import io
from tld import get_tld
import sys
import whois
ascci=""" 
 █████               ██████             █████████             █████   
░░███               ███░░███           ███░░░░░███           ░░███    
 ░███  ████████    ░███ ░░░   ██████  ███     ░░░   ██████   ███████  
 ░███ ░░███░░███  ███████    ███░░███░███          ░░░░░███ ░░░███░   
 ░███  ░███ ░███ ░░░███░    ░███ ░███░███    █████  ███████   ░███    
 ░███  ░███ ░███   ░███     ░███ ░███░░███  ░░███  ███░░███   ░███ ███
 █████ ████ █████  █████    ░░██████  ░░█████████ ░░████████  ░░█████ 
░░░░░ ░░░░ ░░░░░  ░░░░░      ░░░░░░    ░░░░░░░░░   ░░░░░░░░    ░░░░░
 """
ascii= ascci +"\n\t\t\t[ Made by Moise ]"
print (ascii)

##functions
def create_dir(dir):
 if not os.path.exists(dir):
  os.makedirs(dir)
def create_file(path,data):
  with open(path,"w") as file:
   file.write(data)
   file.close
def get_ip(url):
 if url.startswith('https://'):
  d=url.removeprefix('https://')
 else:
  d=url
 cmd="host "+d 
 proc=os.system(cmd)
 res= str(proc.read())
 mark= res.find('has address') + 12
 return res[mark:].splitlines()[0]
def get_robot_file(url):
 if url.endswith('/'):
  path=url
 else:
  path=url +'/'
 t= urllib.request.urlopen(path+"robots.txt",data=None)
 data= io.TextIOWrapper(t,encoding="utf 8")
 return data.read()
##Constant
dir= "./infogat_result"
path= dir+"/info.txt"
##Main
try:
 os.system('proxychains4')
 url = input ("Entrez l'url du site\n>>>>")
 topleveldomain=get_tld(url)
 ip_adresse= get_ip(url)
 who=whois.whois(url)
 robot_file=get_robot_file(url)
 final="TLD : "+topleveldomain+"\n---------------------------"+"\n\nAdresse Ip : "+ip_adresse+"\n-----------------------------\n\n"+str(who)+"\n---------------------------\n\n"+robot_file
 create_dir(dir)
 create_file(path,final)
except KeyboardInterrupt:
 print ('\nbye :)')
 sys.exit()
