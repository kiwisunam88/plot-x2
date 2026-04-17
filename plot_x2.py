import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 400)
y = x ** 2

plt.figure(figsize=(8, 6))
plt.plot(x, y, color='royalblue', linewidth=2)
plt.title("Graph of y = x²", fontsize=16)
plt.xlabel("x")
plt.ylabel("y")
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()
