import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
t = np.linspace(0,2*np.pi,100)
z = np.exp(1j * t)
x = z.real
y = z.imag
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.set_title("Rotation (Complex Plane)")
ax1.set_xlabel("real")
ax1.set_ylabel("imag")
ax1.axis("equal")
ax1.set_xlim(-1.2, 1.2)
ax1.set_ylim(-1.2, 1.2)
ax1.plot(x, y) 
point, = ax1.plot([], [], 'o')
ax2.set_title("Projection -> Sine wave")
ax2.set_xlabel("time")
ax2.set_ylabel("sin(t)")
ax2.set_xlim(0, 2*np.pi)
ax2.set_ylim(-1.2, 1.2)
line, = ax2.plot([], [])
def update(frame):
    point.set_data([x[frame]], [y[frame]])
    line.set_data(t[:frame+1], y[:frame+1])
    return point, line
ani = FuncAnimation(fig, update, frames=len(t), interval=30, blit=True)

plt.show()
