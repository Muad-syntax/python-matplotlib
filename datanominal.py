import matplotlib.pyplot as plt

kategori = ['Merah', 'Biru', 'Hijau', 'Kuning']
jumlah = [15, 30, 10, 25]
warna = ['#ff9999','#66b3ff','#99ff99','#ffcc99']

plt.figure(figsize=(6, 6))

plt.pie(jumlah, labels=kategori, colors=warna, autopct='%1.1f%%', startangle=90)

plt.title("Data Nominal: Warna Favorit")
plt.savefig("data-nominal.png")

plt.show()