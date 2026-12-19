
print("======================================")
print(" SISTEM PERHITUNGAN ANGGARAN MBG")
print("======================================")

nama_sekolah = input("Masukkan nama sekolah: ")
jumlah_siswa = int(input("Jumlah siswa penerima MBG: "))
biaya_porsi = int(input("Biaya makanan per porsi: Rp"))
biaya_operasional = int(input("Biaya operasional per hari: Rp"))
jumlah_hari = int(input("Jumlah hari perhitungan: "))

if jumlah_siswa <= 0 or biaya_porsi < 0 or biaya_operasional < 0 or jumlah_hari <= 0:
    print("Data tidak valid!")
else:
    total_harian = (jumlah_siswa * biaya_porsi) + biaya_operasional
    total_anggaran = 0

    print("\n========== RINCIAN ANGGARAN ==========")
    print("Sekolah:", nama_sekolah)
    print("Jumlah siswa:", jumlah_siswa)
    print("Anggaran per hari: Rp", total_harian)

    if total_harian >= 10000000:
        print("Kategori anggaran: Besar")
    elif total_harian >= 5000000:
        print("Kategori anggaran: Sedang")
    else:
        print("Kategori anggaran: Kecil")

    for hari in range(1, jumlah_hari + 1):
        print("Hari ke-", hari, ": Rp", total_harian)
        total_anggaran += total_harian

    print("--------------------------------------")
    print("Total anggaran:", jumlah_hari, "hari")
    print("Rp", total_anggaran)
    print("======================================")
