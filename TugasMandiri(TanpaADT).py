ListNama = []
ListNilai = []

while True:
    print('\n___Menu Input Nama dan Nilai___')
    
    nama = input('Masukkan nama: ')
    nilai = input('Masukkan nilai: ')

    ListNama.append(nama)
    ListNilai.append(nilai)
    
    asking = input('Input lagi? Y/N: ')
    if asking.upper() == 'N':
        break

print('\n___DATA SISWA___')
for i in range(len(ListNama)):
    print(f"Nama: {ListNama[i]}, Nilai: {ListNilai[i]}")