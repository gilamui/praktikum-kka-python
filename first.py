x = 1
y = 'String'
z = [1,2,3,4]
print('tipe data x adalah', type(x))
print('tipe data y adalah', type(y))
print('tipe data z adalah', type(z))

listBelanja = ['beras','minyak','telur']
listBelanja.append('gula')
listBelanja.append('telur')
print('List Belanja')
for x in listBelanja:
    print(x)

daftar_harga = {'beras':12000,'minyak':17000,'telur':24000,'gula':15000,'kopi':20000}
list_harga = [daftar_harga[x] for x in listBelanja]
print(sum(list_harga))

def luasPersegiPanjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return 'Luas: ', luas, '  Keliling: ', keliling
print(luasPersegiPanjang(10,10))

usia = int(input("Inputkan Usia"))
if usia >= 0  and usia < 15:
    print("anak")
if usia > 14 and usia < 25:
    print("remaja")
if usia > 24 and usia < 50:
    print("dewasa")
if usia > 50:
    print("lansia")