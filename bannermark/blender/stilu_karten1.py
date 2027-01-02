"""Karten Versunkene Stadt, Große Mauer, Wasserfälle, Eissee (kr_, kw_, bridge_, kf_, ki_) im neuen Stil, siehe stilu_orte.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stilu_orte import *
TEXT = [('n = max(2, round(h / .34))', 'n = max(2, round(h / .5))'), ('k.R(.44, .74)', 'k.R(.72, 1.1)'), ('brk * .18', 'brk * .05'), ('OCHR, OCHR2, OCHR3, EARTH, BRICK = 0xb79a6e, 0xccb184, 0x9a7f58, 0xa98a5e, 0xa8664a', 'OCHR, OCHR2, OCHR3, EARTH, BRICK = 0xdcc294, 0xecd8ae, 0xc6ab7f, 0xcdb385, 0xcfa781')]
if __name__ == '__main__': satz('karten1', text=TEXT)
