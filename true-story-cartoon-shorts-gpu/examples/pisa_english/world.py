import sys,os;H0=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[os.path.join(H0,'..','eng'),os.path.join(H0,'..')]
from wl import *
from sets import load
# the builders of these sets are in sets/s38.py
if __name__=='__main__':main({'piazza':load('s38','piazza'),'purana':load('s38','purana'),'kata':load('s38','kata')},None,samples=5)
