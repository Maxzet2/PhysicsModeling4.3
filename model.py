import numpy as np
import matplotlib.pyplot as plt

v0 = 300.0
l = 550.0
g = 9.81
k = 0.02
dt = 0.01

def trajectory(alpha, drag):
    vx = v0 * np.cos(alpha)
    vy = v0 * np.sin(alpha)
    x = 0.0
    y = 0.0
    xs = [x]
    ys = [y]
    while y >= 0 and x <= l * 1.2:
        if drag:
            vx += -k * vx * dt
            vy += (-k * vy - g) * dt
        else:
            vy += -g * dt
        x += vx * dt
        y += vy * dt
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

def miss(alpha):
    x, y = trajectory(alpha, True)
    return y[np.argmin(np.abs(x - l))]

a1 = 0.01
a2 = np.pi / 2 - 0.01

for _ in range(50):
    am = 0.5 * (a1 + a2)
    if miss(a1) * miss(am) <= 0:
        a2 = am
    else:
        a1 = am

alpha = 0.5 * (a1 + a2)

x_d, y_d = trajectory(alpha, True)

plt.figure(figsize=(9, 5))
plt.plot(x_d, y_d, label="С сопротивлением")
plt.xlabel("x")
plt.ylabel("h")
plt.grid()
plt.legend()
plt.show()