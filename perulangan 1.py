listkota = [

    'jakarta', 'surabaya', 'depok', 'bekasi', 'solo',
    'jogjakarta','semarang', 'makassar'
]
kotaYangDicari = input('Ketik nama kota yang kamu cari: ')
for i, kota in enumerate(listkota):
    # kita ubah katanya ke lowercase agar
    # menjadi case insensitve
    if kota.lower() == kotaYangDicari.lower():
        print('kota yang anda cari berada pada index', i)
        break
    else:
        print('Maaf kota yang anda cari tidak ada')

