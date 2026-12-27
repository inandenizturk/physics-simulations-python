# Physics Simulations in Python

Numerical simulations of classical mechanics problems, written from scratch in Python
(NumPy + Matplotlib). Each simulation is checked against analytical theory where one exists.

## Projects

### 1. Damped Harmonic Oscillator — `osilator.py`
An `Osilator` class that integrates m·x'' = −kx − bv with the Euler–Cromer method
and tracks kinetic, potential and total energy.

### 2. Projectile Motion with Quadratic Air Drag — `atis.py`, `yorunge.py`, `aci_tarama.py`
- `EgikAtis` class with drag force F = −c·|v|·v⃗ (no closed-form solution)
- Without drag the simulated range matches theory (40.8 m for v₀ = 20 m/s, 45°)
- With drag (k = 0.05) the range drops to **17.3 m** and the trajectory becomes asymmetric
- Angle sweep shows the optimal launch angle drops from 45° to **38°** with drag

### 3. Runge–Kutta 4 vs Euler–Cromer — `rk4_karsilastirma.py`
RK4 implemented from scratch and compared with Euler–Cromer on a frictionless oscillator
(dt = 0.1, 100 s):
- Euler–Cromer: total energy oscillates by about **±5%**
- RK4: energy error on the order of **10⁻⁵**

### 4. Planetary Orbits & Kepler's Laws — `kepler.py`
Sun–planet system in astronomical units (AU, years, GM = 4π²), integrated with
a vectorized RK4.
- **1st law:** elliptical orbit with the Sun at a focus
- **2nd law:** areal velocity stays constant (2.5 AU²/yr, variation < 10⁻⁴)
- **3rd law:** simulated period 0.63 yr vs predicted T = a^(3/2) = 0.626 yr
- Perihelion distance predicted from the vis-viva equation (0.463 AU) matches the simulation

## How to Run

```bash
pip install -r requirements.txt
python kepler.py
```

## Methods
Euler–Cromer, 4th-order Runge–Kutta, parameter sweeps, energy and angular momentum
conservation checks, comparison with analytical solutions.

## Author
İnan Deniz Türk — Physics Engineering, Hacettepe University
GitHub: [inandenizturk](https://github.com/inandenizturk)
