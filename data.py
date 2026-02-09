import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y1 = [1, 4, 9, 16, 25]
y2 = [1, 2, 3, 4, 5]

width = 0.35

plt.bar(x - width/2, y1, width=width, label='Kuadrat', color='orange')
plt.bar(x - width/2, y2, width=width, label='Linear', color='grey')

plt.title("Perbandingan Linear vs Kuadrat")
plt.xlabel("Input")
plt.ylabel("Output")
plt.legend()
plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plt.savefig('data.png')

plt.show()