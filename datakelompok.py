import matplotlib.pyplot as plt

interval_berat = ['40-44', '45-59', '50-54']
jumlah_orang = [3, 7, 10]

plt.figure(figsize=(8, 5))

bars = plt.bar(interval_berat, jumlah_orang, color=['green', 'orange', 'purple'])

plt.bar_label(bars)

plt.title("Sebaran Data Tunggal: Nilai Ulangan Metematika")
plt.xlabel("Interval Berat Badan (kg)")
plt.ylabel("Frekuensi (Orang)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig("data-kelompok.png")

plt.show()