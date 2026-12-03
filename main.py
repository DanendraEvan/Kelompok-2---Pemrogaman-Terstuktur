from harga import nama_menu, harga_menu
from diskon import hitung_diskon, total_bayar
from pembayaran import cek_pembayaran, hitung_kembalian

def tampilkan_daftar_menu():
    print("=== KASIR KANTIN KAMPUS ===")
    print("1.", nama_menu(1), "- Rp", harga_menu(1))
    print("2.", nama_menu(2), "- Rp", harga_menu(2))
    print("3.", nama_menu(3), "- Rp", harga_menu(3))

def main():
    tampilkan_daftar_menu()
    kode = int(input("Kode menu : "))
    jumlah = int(input("Jumlah porsi : "))

    if harga_menu(kode) == 0:
        print("Kode menu tidak ada")
    elif jumlah <= 0:
        print("Jumlah porsi harus lebih dari 0")
    else:
        total = harga_menu(kode) * jumlah
        diskon = hitung_diskon(total)
        tagihan = total_bayar(total, diskon)

        print("Pesanan :", nama_menu(kode), "x", jumlah)
        print("Total : Rp", total)
        print("Diskon : Rp", diskon)
        print("Tagihan : Rp", tagihan)

        uang = int(input("Uang dibayar : Rp "))
        print(cek_pembayaran(uang, tagihan))
        print("Kembalian : Rp", hitung_kembalian(uang, tagihan))

if __name__ == "__main__":
    main()