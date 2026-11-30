import harga
import diskon
import pembayaran
#Arga Baik Banget
# Haii Nama Saya Arga, Saya Seorang Mahasiswa Di Universitas Bina Sarana Informatika, Saya Sangat Senang Bisa Membantu Anda Dalam Membuat Program Kasir Kantin Kampus Ini. Semoga Program Ini Bisa Membantu Anda Dalam Mengelola Transaksi Di Kantin Kampus Anda. Terima Kasih.
def tampilkan_menu():
    print("=== KASIR KANTIN KAMPUS ===")
    print("1. Nasi Goreng - Rp 15000")
    print("2. Mie Ayam - Rp 12000")
    print("3. Es Teh - Rp 5000")

def menu():
    tampilkan_menu()
    kode = int(input("Kode menu : "))
    porsi = int(input("Jumlah porsi : "))

    nama = harga.nama_menu(kode)
    harga_satuan = harga.harga_menu(kode)

    if harga_satuan == 0:
        print("Kode menu tidak ditemukan.")
        return

    total = harga_satuan * porsi
    potongan = diskon.hitung_diskon(total)
    tagihan = diskon.total_bayar(total, potongan)

    print(f"Pesanan : {nama} x {porsi}")
    print(f"Total : Rp {total}")
    print(f"Diskon : Rp {potongan}")
    print(f"Tagihan : Rp {tagihan}")

    uang = int(input("Uang dibayar : Rp "))

    if pembayaran.cek_pembayaran(uang, tagihan):
        kembalian = pembayaran.hitung_kembalian(uang, tagihan)
        print("Pembayaran berhasil")
        print(f"Kembalian : Rp {kembalian}")
    else:
        kurang = tagihan - uang
        print(f"Pembayaran gagal, uang kurang Rp {kurang}")

menu()