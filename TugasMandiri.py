DataSiswa = {}

def TambahSiswa(nama, nilai):
    DataSiswa[nama] = nilai
    print(f'Data siswa dengan nama {nama} dengan {nilai} berhasil disimpan !')
    print('Terimakasih telah mempercayai kami🙏')

def LihatSemua():
    print('\n___DATA SISWA SMK SINI__')
    for nama, nilai in DataSiswa.items():
        print (f'Nama : {nama}')
        print (f'Nilai : {nilai}')
    print ('\n_______________________')

while True:
    print ('\n___Menu Input Nilai Siswa___')

    inputNama = input('Masukkan nama siswa: ')
    inputNilai = input('Masukkan nilai: ')

    TambahSiswa(inputNama, inputNilai)

    asking = input ('input lagi? Y/N:')
    if asking.upper() == 'N':
        break

LihatSemua