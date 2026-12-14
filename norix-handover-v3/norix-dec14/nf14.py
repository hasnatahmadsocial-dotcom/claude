# CP11 builder: nf7.py definitions + the 12 Dec 7 pages (for the cannibal check) + CP11 (pn14.py). Run from norix-dec14/: python3 -I nf14.py
import os,json,re
here=os.getcwd(); os.chdir('../norix-dec7')
exec(open('nf7.py').read().split("if __name__")[0])
src7=open('nf7.py').read(); MAIN=src7.split("if __name__=='__main__':")[1]
os.chdir(here)
exec(open('pn14.py').read())
_content=content
def content(d):
    c=_content(d)
    if d.get('new'): c[1]=('p','**Product URL:** None yet (new product). Suggested handle: '+d['handle'])
    return c
if __name__=='__main__':
    exec(MAIN.replace('\n    ','\n'))
