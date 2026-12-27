import numpy as np
import matplotlib.pyplot as plt
import math
def turev(x, v, k, m, b):
    dx = v
    a = -(b / m) * v - (k / m) * x
    dv = a

    return dx, dv

def rk4_adim(x,v,dt,k,m,b):
    k1x, k1v= turev(x,v,k,m,b)
    k2x, k2v = turev(x+dt/2*k1x,v+dt/2*k1v,k,m,b)
    k3x, k3v = turev(x + dt / 2 * k2x, v + dt / 2 * k2v, k, m, b)
    k4x, k4v = turev(x + dt*k3x, v + dt*k3v, k, m, b)


    x_yeni = x + dt/6*(k1x+2*k2x+2*k3x+k4x)
    v_yeni = v + dt/6 * (k1v + 2*k2v + 2*k3v + k4v)


    return x_yeni, v_yeni

dt = 0.1
adim_sayisi = int(100 / dt)
zaman = [i * dt for i in range(adim_sayisi)]

# --- RK4 ---
x, v = 1, 0
E_rk4 = []
for i in range(adim_sayisi):
    x, v = rk4_adim(x, v, dt, 1, 1, 0)
    E_rk4.append(0.5*v**2 + 0.5*x**2)

# --- Euler–Cromer ---
x, v = 1, 0
E_ec = []
for i in range(adim_sayisi):
    a = -x
    v = v + a*dt
    x = x + v*dt
    E_ec.append(0.5*v**2 + 0.5*x**2)

# --- Grafik ---
plt.plot(zaman, E_ec, label="Euler–Cromer")
plt.plot(zaman, E_rk4, label="RK4")
plt.xlabel("Zaman (s)")
plt.ylabel("Toplam enerji (J)")
plt.title("Enerji korunumu: RK4 vs Euler–Cromer (dt = 0.1)")
plt.legend()
plt.grid()
plt.show()
