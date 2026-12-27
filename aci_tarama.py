from matplotlib import pyplot as plt
from atis import EgikAtis

acilar = []
menziller = []

for aci in range(10, 81):
    top = EgikAtis(20, aci, 9.81, k=0.05)    # ← "top" burada doğuyor
    top.simule_et(0.01)
    acilar.append(aci)
    menziller.append(top.menzil())

en_buyuk_menzil = max(menziller)
en_buyuk_aci = acilar[menziller.index(en_buyuk_menzil)]
print("En iyi açı:", en_buyuk_aci, "derece, menzil:", en_buyuk_menzil)

plt.plot(acilar, menziller)
plt.xlabel("Açı (derece)")
plt.ylabel("Menzil (m)")
plt.title("Hava direnci ile menzil – açı grafiği")
plt.grid(True)
plt.show()