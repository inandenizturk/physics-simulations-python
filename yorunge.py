import matplotlib.pyplot as plt
from atis import EgikAtis

top1 = EgikAtis(20,45,9.81,k= 0)
top2 = EgikAtis(20,45,9.81,k= 0.05) #direncli
top1.simule_et(0.01)
top2.simule_et(0.01)
top1.ciz("Direncsiz")
top2.ciz("Direncli")

plt.xlabel("Yatay mesafe (m)")
plt.ylabel("Yükseklik (m)")
plt.grid(True)
plt.legend()
plt.show()