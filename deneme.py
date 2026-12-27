from osilator import Osilator
from matplotlib import pyplot as plt

osc = Osilator(1, 1, 0.1, 1, 0)
osc.simule_et(10, 0.01)
print(osc.x_liste[-1])

from atis import EgikAtis

top1 = EgikAtis(20, 45, 9.81)
top1.simule_et(0.01)
print("Dirençsiz:",top1.menzil())

top2 = EgikAtis(20,45,9.81,k = 0.05)
top2.simule_et(0.01)
print("Direncli:",top2.menzil())



