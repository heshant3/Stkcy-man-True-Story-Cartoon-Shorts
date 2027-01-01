# 3D sets. preview: python3 world.py lawn prev      full: done by scripts/render.py
import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H0,'..','eng'),os.path.join(H0,'..')]
from wl import *
from wsets import *
from sets import load
# own set: a function that builds it, for example
# def hill():meadow();trees([(-6,16),(7,18)]);horizon();sun(4.6,(1,.93,.78),(.60,.76,1),1.25)
if __name__=='__main__':main({'lawn':load('s41','mahal'),'street':load('s11','town')},None,samples=5)
