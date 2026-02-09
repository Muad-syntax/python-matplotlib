import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
tinggi_badan = np.random.normal(165, 5, 100)

plt.figure(figsize=(8, 5))

# Membuat Histogram
# bins=10 artinya data akan dibagi menjadi 10 kelompok interval otomatis
plt.hist(tinggi_badan, bins=10, color='teal', edgecolor='black', alpha=0.7)

plt.title("Histogram Data Kontinu (Tinggi Badan)")
plt.xlabel("Tinggi Badan (cm)")
plt.ylabel("Frekuensi")
plt.grid(axis='y', alpha=0.5)
plt.savefig("Histogram.png")

plt.show()