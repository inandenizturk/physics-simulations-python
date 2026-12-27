import matplotlib.pyplot as plt
import numpy as np

GM = 4 * np.pi**2


def turev(x, y, vx, vy):
    r = np.sqrt(x**2 + y**2)
    ax = -GM * x / r**3
    ay = -GM * y / r**3
    return vx, vy, ax, ay


def turev_s(s):
    x, y, vx, vy = s
    return np.array(turev(x, y, vx, vy))


def rk4_adim(s, dt):
    k1 = turev_s(s)
    k2 = turev_s(s + dt/2 * k1)
    k3 = turev_s(s + dt/2 * k2)
    k4 = turev_s(s + dt * k3)
    s_yeni = s + dt/6 * (k1 + 2*k2 + 2*k3 + k4)
    return s_yeni

# --- Simülasyon ---
s = np.array([1.0, 0.0, 0.0, 5.0])
dt = 0.01
adim_sayisi = int(1 / dt)

x_liste = [s[0]]
y_liste = [s[1]]
alan_hizlari = []

for i in range(adim_sayisi):
    y_eski = s[1]
    s = rk4_adim(s, dt)
    y_yeni = s[1]

    if y_eski < 0 and y_yeni >= 0:
        print("Bir tur tamamlandı! t =", (i + 1) * dt)

    x_liste.append(s[0])
    y_liste.append(s[1])
    alan_hizi = 0.5 * abs(s[0]*s[3] - s[1]*s[2])
    alan_hizlari.append(alan_hizi)

print("Alan hızı min:", min(alan_hizlari))
print("Alan hızı max:", max(alan_hizlari))
# --- Grafik ---
plt.plot(x_liste, y_liste, label="Dünya")
plt.plot(0, 0, "o", color="orange", markersize=15, label="Güneş")
plt.axis("equal")
plt.xlabel("x (AU)")
plt.ylabel("y (AU)")
plt.title("Dünya'nın yörüngesi (RK4)")
plt.legend()
plt.grid()
plt.show()