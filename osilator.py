from IPython.lib.clipboard import osx_clipboard_get
#from osilator import Osilator
import matplotlib.pyplot as plt
import numpy as np
import math
#osilator = Osilator()
class Osilator:
    def __init__(self,m, k, b, x0, v0):
        self.m = m
        self.k = k
        self.b = b
        self.x0 = x0
        self.v0 = v0
        #self.y0 = y0
        #v_liste = [v]


    def simule_et(self,toplam_sure,dt):
        x = self.x0
        v = self.v0
        t = 0
        t_liste = [t]
        x_liste = [x]
        v_liste = [v]

        for adim in range(int(toplam_sure / dt)):
            a = -(self.b / self.m) * v - (self.k / self.m) * x
            v = v + a * dt
            x = x + v * dt
            t = t + dt
            t_liste.append(t)
            x_liste.append(x)
            v_liste.append(v)
        self.t_liste = np.array(t_liste)
        self.x_liste = np.array(x_liste)
        self.v_liste = np.array(v_liste)
    def enerji(self):
        E_k = 0.5*self.v_liste**2
        E_p = 0.5 * self.k * self.x_liste ** 2
        return E_k, E_p, E_k+E_p
osc = Osilator(1,1,0.1,1,0)
osc.simule_et(10,0.01)
#print(osc.x_liste[-1])
