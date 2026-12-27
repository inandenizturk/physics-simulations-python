import numpy as np
import matplotlib.pyplot as plt
import math

class EgikAtis:
    def __init__(self, v0, aci, g, k=0):
        self.v0 = v0
        self.aci = aci
        self.g = g
        self.k = k

    def simule_et(self, dt):
        x, y = 0, 0
        radyan = np.radians(self.aci)
        vx = self.v0 * np.cos(radyan)
        vy = self.v0 * np.sin(radyan)

        x_liste = [x]
        y_liste = [y]

        while y >= 0:
            # hız büyüklüğü
            v = np.sqrt(vx**2 + vy**2)

            # ivmeler
            ax = -self.k * v * vx
            ay = -self.g - self.k * v * vy

            # hızları güncelle
            vx = vx + ax * dt
            vy = vy + ay * dt

            # konumları güncelle
            x = x + vx * dt

            y = y + vy*dt
            x_liste.append(x)
            y_liste.append(y)

        self.x_liste = x_liste
        self.y_liste = y_liste

    def menzil(self):
        return self.x_liste[-1]
    def ciz(self,etiket):
        plt.plot(self.x_liste, self.y_liste, label=etiket)
