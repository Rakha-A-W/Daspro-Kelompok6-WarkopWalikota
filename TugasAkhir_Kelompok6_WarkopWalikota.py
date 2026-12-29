# TUGAS AKHIR DASAR PEMROGRAMAN
# SISTEM KASIR WARKOP WALIKOTA - KELOMPOK 6
#
# Anggota 1: Stipen Immanuel       266250116
# Anggota 2: Uswatun Khasanah      266250114 
# Anggota 3: Imam al'anfal         266250113 
# Anggota 4: Rakha Aditya Wijaya   266250115 

# DATA MENU
kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12] 

# stipen immanuel - 266250116
def stipen_proses_pesanan():
    stipen_keranjang_nama = []
    stipen_keranjang_jumlah = []
    stipen_keranjang_harga = []
    stipen_subtotal = 0
    stipen_pesan_es_teh = False

    while True:
        print("\nDAFTAR MENU")
        for stipen_i in range(4):
            print(kode_menu[stipen_i], nama_menu[stipen_i], "- Rp", harga_menu[stipen_i], "- Stok:", stok_menu[stipen_i])

        print("0. Selesai")
        stipen_pilihan = input("Pilih menu: ")

        if not stipen_pilihan.isdecimal():
            print("Masukkan angka.")
            continue

        stipen_pilihan = int(stipen_pilihan)

        if stipen_pilihan == 0:
            break

        if stipen_pilihan < 1 or stipen_pilihan > 4:
            print("Menu tidak tersedia.")
            continue

        stipen_indeks = stipen_pilihan - 1
        stipen_jumlah_input = input("Jumlah porsi: ")

        if not stipen_jumlah_input.isdecimal():
            print("Jumlah harus angka.")
            continue

        stipen_jumlah = int(stipen_jumlah_input)

        if stipen_jumlah <= 0:
            print("Jumlah harus lebih dari 0.")
            continue

        stipen_sudah_dipesan = 0
        for stipen_i in range(len(stipen_keranjang_nama)):
            if stipen_keranjang_nama[stipen_i] == nama_menu[stipen_indeks]:
                stipen_sudah_dipesan += stipen_keranjang_jumlah[stipen_i]

        if stipen_jumlah + stipen_sudah_dipesan > stok_menu[stipen_indeks]:
            print("Stok tidak mencukupi.")
            continue

        stipen_keranjang_nama.append(nama_menu[stipen_indeks])
        stipen_keranjang_jumlah.append(stipen_jumlah)
        stipen_keranjang_harga.append(harga_menu[stipen_indeks])
        stipen_subtotal += harga_menu[stipen_indeks] * stipen_jumlah

        if stipen_indeks == 1:
            stipen_pesan_es_teh = True

    if stipen_subtotal == 0:
        print("Pesanan kosong.")
        return [], [], [], 0, False

    print("\nSubtotal: Rp", stipen_subtotal)
    stipen_konfirmasi = input("Konfirmasi pesanan? (Y/T): ")

    if stipen_konfirmasi.upper() != "Y":
        print("Pesanan dibatalkan.")
        return [], [], [], 0, False

    for stipen_i in range(len(stipen_keranjang_nama)):
        for stipen_j in range(4):
            if stipen_keranjang_nama[stipen_i] == nama_menu[stipen_j]:
                stok_menu[stipen_j] -= stipen_keranjang_jumlah[stipen_i]

    return (stipen_keranjang_nama, stipen_keranjang_jumlah,
            stipen_keranjang_harga, stipen_subtotal, stipen_pesan_es_teh)

# uswatun khasanah - 266250114
def uswatun_hitung_diskon_biaya(uswatun_subtotal, uswatun_pesan_es_teh, uswatun_voucher_valid):
    uswatun_diskon = (uswatun_subtotal // 35000) * 5000

    uswatun_diskon_voucher = 0
    if uswatun_voucher_valid:
        uswatun_diskon_voucher = 5000

    uswatun_setelah_diskon = uswatun_subtotal - uswatun_diskon - uswatun_diskon_voucher
    if uswatun_setelah_diskon < 0:
        uswatun_setelah_diskon = 0

    uswatun_tarif_pajak = 8
    if uswatun_pesan_es_teh:
        uswatun_tarif_pajak = 4

    uswatun_pajak = uswatun_setelah_diskon * uswatun_tarif_pajak // 100
    uswatun_total_bayar = uswatun_setelah_diskon + uswatun_pajak

    return uswatun_diskon, uswatun_diskon_voucher, uswatun_tarif_pajak, uswatun_pajak, uswatun_total_bayar

# imam - 266250113
def imam_cek_voucher(kode_voucher):
    if len(kode_voucher) != 8:
        return False

    if not kode_voucher[3].isdigit():
        return False

    if not kode_voucher[4].isdigit():
        return False

    if int(kode_voucher[3]) % 2 == 1 and int(kode_voucher[4]) % 2 == 1:
        return True

    return False















# rakha - 266250115
def rakha_laporan_harian(rakha_nama, rakha_daftar_nama, rakha_daftar_jumlah,rakha_daftar_harga, rakha_subtotal, rakha_diskon,rakha_diskon_voucher, rakha_tarif_pajak, rakha_pajak, rakha_total):
    print("\n===== WARKOP WALIKOTA =====")
    print("Pelanggan:", rakha_nama)

    for rakha_i in range(len(rakha_daftar_nama)):
        print(rakha_daftar_nama[rakha_i], "x", rakha_daftar_jumlah[rakha_i],"= Rp", rakha_daftar_jumlah[rakha_i] * rakha_daftar_harga[rakha_i])

    print("Subtotal: Rp", rakha_subtotal)
    print("Diskon khusus: Rp", rakha_diskon)
    print("Diskon voucher: Rp", rakha_diskon_voucher)
    print("Pajak", str(rakha_tarif_pajak) + "%: Rp", rakha_pajak)
    print("TOTAL BAYAR: Rp", rakha_total)

    rakha_file_laporan = open("laporan_warkop_walikota.txt", "a")
    rakha_file_laporan.write("\nPelanggan: " + rakha_nama + "\n")

    for rakha_i in range(len(rakha_daftar_nama)):
        rakha_file_laporan.write(rakha_daftar_nama[rakha_i] + " x " + str(rakha_daftar_jumlah[rakha_i]) + "\n")

    rakha_file_laporan.write("Subtotal: Rp" + str(rakha_subtotal) + "\n")
    rakha_file_laporan.write("Diskon khusus: Rp" + str(rakha_diskon) + "\n")
    rakha_file_laporan.write("Diskon voucher: Rp" + str(rakha_diskon_voucher) + "\n")
    rakha_file_laporan.write("Pajak: Rp" + str(rakha_pajak) + "\n")
    rakha_file_laporan.write("TOTAL_BAYAR|" + str(rakha_total) + "\n")
    rakha_file_laporan.close()

# rakha - 266250115
def rakha_tutup_kasir():
    rakha_total_harian = 0
    rakha_file_laporan = open("laporan_warkop_walikota.txt", "r")

    for rakha_baris in rakha_file_laporan:
        if rakha_baris.startswith("TOTAL_BAYAR|"):
            rakha_total_harian += int(rakha_baris[12:].strip())

    rakha_file_laporan.close()
    print("Total pendapatan harian: Rp", rakha_total_harian)


# PROGRAM UTAMA
print("KASIR WARKOP WALIKOTA - KELOMPOK 6")

file_awal = open("laporan_warkop_walikota.txt", "w")
file_awal.write("LAPORAN HARIAN WARKOP WALIKOTA\n")
file_awal.close()

while True:
    print("\n1. Transaksi")
    print("2. Tutup kasir")
    menu = input("Pilih: ")

if menu == "1":
        nama_pelanggan = input("Nama pelanggan: ")

        (daftar_nama, daftar_jumlah, daftar_harga,
         subtotal, pesan_es_teh) = stipen_proses_pesanan()

        if subtotal == 0:continue

        voucher_valid = False
        pakai_voucher = input("Pakai voucher? (Y/T): ")

        if pakai_voucher.upper() == "Y":
            voucher = input("Masukkan voucher: ")
            voucher_valid = imam_cek_voucher(voucher)

            if voucher_valid:
                print("Voucher valid.")
            else:
                print("Voucher tidak valid.")

(diskon, diskon_voucher, tarif_pajak, pajak, total) = uswatun_hitung_diskon_biaya(subtotal, pesan_es_teh, voucher_valid)

        rakha_laporan_harian(nama_pelanggan, daftar_nama, daftar_jumlah, daftar_harga, subtotal, diskon, diskon_voucher, tarif_pajak, pajak, total)

    elif menu == "2":
        konfirmasi = input("Tutup kasir? (Y/T): ")

        if konfirmasi.upper() == "Y":
            total_harian = 0
            file_laporan = open("laporan_warkop_walikota.txt", "r")

            for baris in file_laporan:
                if baris.startswith("TOTAL_BAYAR|"):
                    total_harian += int(baris[12:].strip())

            file_laporan.close()

            print("Total pendapatan harian: Rp", total_harian)
            print("\nSisa stok:")
            for i in range(4):
                print(nama_menu[i], ":", stok_menu[i])

            print("Kasir ditutup.")
            break

    else:
        print("Pilihan tidak tersedia.")
