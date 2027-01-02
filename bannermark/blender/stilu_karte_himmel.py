"""Karte Himmelsinseln (sk_, pwind) im neuen Stil, siehe stilu_orte.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stilu_orte import *
TEXT = [('GRAS = (0x648a40, 0x739a48, 0x567a38)', 'GRAS = (0x44702e, 0x4b7832, 0x3d662a)')]
if __name__ == '__main__': satz('karte_himmel', text=TEXT, teile={'busch': lambda k, p, r: busch_(k, p, r * 1.15, 3), 'baum': lambda k, p, s=1.: baum_(k, p, s * 1.1, True)})
