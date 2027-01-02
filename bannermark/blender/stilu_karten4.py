"""Karten Titanenbäume, Tunnel, Königsgräber, Wracks, Räuberkönig, Mammut (kx_, titan, adit, ks_, kp_, ptomb, kw_, plight, kb_, pking, km_) im neuen Stil, siehe stilu_orte.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stilu_orte import *
TEXT = [('KALK = (0xd9bf8c, 0xe6d0a2, 0xc8ab77, 0xdfc696)', 'KALK = (0xe0c794, 0xf0dcb0, 0xcfb588, 0xe6cf9f)'), ('c, c2 = 0xdcc08a, 0xc4a56f', 'c, c2 = 0xe6cb96, 0xd0b27e'), ('c, c2 = 0xd2b27c, 0xb8955f', 'c, c2 = 0xe2c592, 0xcaab7a'), ('0xc98f6a, jit=.04', '0xdcb694, jit=.04')]
if __name__ == '__main__': satz('karten4', text=TEXT)
