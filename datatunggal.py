import matplotlib.pyplot as plt
import numpy as np

nilai_siswa = [70, 85, 75, 90, 80, 70, 85, 95, 80, 85]
nomor_urut = range(1, len(nilai_siswa) + 1)

rata_rata = np.mean(nilai_siswa)

plt.figure(figsize=(8, 5))

plt.scatter(nomor_urut, nilai_siswa, color='blue', label='Nilai Siswa', s=100, zorder=2)
plt.plot(nomor_urut, nilai_siswa, color='skyblue', label='-',alpha=0.5 , zorder=1)

plt.axhline(y=rata_rata, color='red', linestyle='--', label=f'Rata-rata: {rata_rata}')

plt.title("Sebaran Data Tunggal: Nilai Ulangan Metematika")
plt.xlabel("Nomor Urut Siswa")
plt.ylabel("Nilai")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig("data-tunggal.png")

plt.show()