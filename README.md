# Daspro-Kelompok6-WarkopWalikota
Sistem Kasir Warkop Walikota

Tugas Akhir Mata Kuliah Dasar Pemrograman, Kelompok 6. Program kasir berbasis terminal (CLI) menggunakan Python tanpa library eksternal.

Anggota dan Pembagian Tugas:

-anggota 1:
  nama: Stipen Immanuel	
    NIM: 266250116	
      tugas: Menu, input pesanan, validasi dan pengurangan stok
      
-anggota 2:
  nama: Uswatun Khasanah
    NIM: 266250114	
      tugas: Diskon khusus, potongan voucher, dan pajak
      
-anggota 3:
  nama: Imam al'anfal
    NIM: 266250113	
      tugas: Validasi kode voucher
      
-anggota 4:
  nama: Rakha Aditya Wijaya
    NIM: 266250115	
      tugas: Struk dan penyimpanan laporan transaksi


Aturan Kelompok 6:
  1. Diskon: Rp5.000 untuk setiap kelipatan subtotal Rp35.000.
  2. Voucher (potongan Rp5.000): panjang 8 karakter, karakter pada indeks ke-3 dan ke-4 berupa angka ganjil. Contoh: WKP57ABC.
  3. Pajak restoran: 8%, menjadi 4% jika memesan Es Teh Tari

Cara Menjalankan:
  1. Pasang Python 3.
  2. Unduh repositori ini (Code > Download ZIP), lalu ekstrak.
  3. Buka terminal di folder hasil ekstrak.
  4. Jalankan:
def stipen_proses_pesanan():
    stipen_keranjang_nama = []
    stipen_keranjang_jumlah = []
    stipen_keranjang_harga = []
    stipen_subtotal = 0
    stipen_pesan_es_teh = False

