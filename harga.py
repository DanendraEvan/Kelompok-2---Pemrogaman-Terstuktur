def nama_menu(kode):
    if kode ==1:
        return "Nasi Goreng"
    elif kode ==2:
        return "Mie Ayam"
    elif kode ==3:
        return "Es Teh"
    else:
        return"tidak valid"

def harga_menu(kode):
    if kode ==1:
        return 15000
    elif kode ==2:
        return 12000
    elif kode==3:
        return 5000
    else:
        return 0