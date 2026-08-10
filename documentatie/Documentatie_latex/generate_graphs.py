import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import os

os.makedirs('imagini', exist_ok=True)

# 1. Plot Gaussian 3D
fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
x, y = np.meshgrid(x, y)
sigma = 1.0
z = (1 / (2 * np.pi * sigma**2)) * np.exp(-(x**2 + y**2) / (2 * sigma**2))
ax.plot_surface(x, y, z, cmap=cm.viridis, linewidth=0, antialiased=True)

# Setam titlul clar si pad-uri mai mari pentru a nu se taia scrisul
ax.set_title("Reprezentare 3D a Distribuției Gaussiene 2D", pad=30)
ax.set_xlabel("Distanța X (pixeli)", labelpad=10)
ax.set_ylabel("Distanța Y (pixeli)", labelpad=10)
ax.set_zlabel("Ponderea Pixelului", labelpad=15)

# Fortam marginile prin subplots_adjust pentru 3D (dar fara sa taiem axa Z)
fig.subplots_adjust(left=0, right=0.9, bottom=0, top=0.9)

plt.savefig('imagini/gaussian_bell.png', dpi=300, bbox_inches='tight', pad_inches=0.4)
plt.close()

# 2. Plot Amdahl's Law
N = np.arange(1, 1024, 1)
P_values = [0.5, 0.75, 0.9, 0.95, 0.99]
plt.figure(figsize=(10, 6))
for P in P_values:
    S = 1 / ((1 - P) + (P / N))
    plt.plot(N, S, label=f'P = {P*100}%')

plt.title("Legea lui Amdahl - Limitele Scalării")
plt.xlabel("Numărul de Procesoare (N)")
plt.ylabel("Accelerație (Speedup - S)")
plt.xscale('log', base=2)
plt.grid(True, which="both", ls="--")
plt.legend(title="Porțiune Paralelizabilă (P)")
plt.savefig('imagini/amdahl_law.png', dpi=300, bbox_inches='tight')
plt.close()

print("Grafice generate cu succes in /imagini")
