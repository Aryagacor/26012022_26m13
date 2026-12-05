#kasir.py
#Tugas 1:kasir dengan diskon yang di ketik pengguna dalam persen

# kasir.py

# INPUT
nama = input("Nama Barang : ")
harga = int(input("Harga Barang : "))
jumlah = int(input("Jumlah Beli : "))
uang = int(input("Uang Bayar : "))

# PROSES
total = harga * jumlah
kembalian = uang - total

# OUTPUT
print("\n=== STRUK KASIR ===")
print("Nama Barang :", nama)
print("Harga       :", harga)
print("Jumlah      :", jumlah)
print("Total       :", total)
print("Uang Bayar  :", uang)
print("Kembalian   :", kembalian)
