"""Karte Schlafender Riese (kg_, kgr_, pherz) im neuen Stil, siehe stilu_orte.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stilu_orte import *
TEXT = [('nz(x, y, z + seed, 1.3) * .22', 'nz(x, y, z + seed, 1.3) * .07'), ('1 + k.R(-.035, .035)', '1 + k.R(-.012, .012)'), ('0xb98a3e', '0xc98a3a'), ('0x8f6a30', '0xb97c32'), ('0x9c7434', '0xc98a3a'), ('0x7c5a28', '0xb97c32')]      # Gürtel: Bronze mit Goldrand
if __name__ == '__main__': satz('karte_riese', text=TEXT, teile={'busch': lambda k, p, s=1.: busch_(k, p, s * .7, 2)})
