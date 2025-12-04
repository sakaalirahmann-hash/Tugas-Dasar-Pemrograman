nama = input("Nama teman : ")
tabungan = int(input("Berapa tabungan : "))

if tabungan >= 100000:
 print("Tabungan kamu banyak", nama)
elif tabungan >= 50000:
 print("Lumayan", nama)
else:
 print("Masih sedikit, nabung lagi", nama)