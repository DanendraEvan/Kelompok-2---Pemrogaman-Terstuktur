def cek_pembayaran(uang, tagihan):
    if uang >= tagihan:
        return "Pembayaran berhasil"
    else:
        return "Uang tidak cukup"

def hitung_kembalian(uang, tagihan):
    if uang >= tagihan:
        return uang - tagihan
    else:
        return 0

if __name__ == "__main__":
    print(cek_pembayaran(60000, 54000))
    print(hitung_kembalian(60000, 54000))
    print(cek_pembayaran(50000, 54000))
    print(hitung_kembalian(50000, 54000))