import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H0,'..','eng'),os.path.join(H0,'..')]
from wl import *
from sets import load
# the builders of these sets are in sets/s39.py
if __name__=='__main__':main({'tat':load('s39','tat'),'khan':load('s39','khan'),'dweep':load('s39','dweep'),'daftar':load('s39','daftar'),'khet':load('s39','khet'),'udan':load('s39','udan'),'manch':load('s39','manch'),'dweep2':load('s39','dweep2')},None,samples=5)
