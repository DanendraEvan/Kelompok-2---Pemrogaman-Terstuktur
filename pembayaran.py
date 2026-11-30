def cek_pembayaran(uang, tagihan):
    if uang >= tagihan:
        return True
    else:
        return False

def hitung_kembalian(uang, tagihan):
    return uang - tagihan
