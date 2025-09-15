# 1. Variabel dan Tipe Data
int_var = 10
float_var = 3.14
str_var = "Halo"
list_var = [1, 2, 3]
bool_var = True

print("1. Variabel dan Tipe Data:")
print(type(int_var))
print(type(float_var))
print(type(str_var))
print(type(list_var))
print(type(bool_var))

# 2. List dan Manipulasi
belanja = ["beras", "minyak", "telur"]

def tambah_item(item):
    belanja.append(item)

tambah_item("kopi")

print("2. List dan Manipulasi:")
for item in belanja:
    print("-", item)
    
# 3. Dictionary
harga_belanja = {
    "beras": 10000,
    "minyak": 17000,
    "telur": 24000,
    "kopi": 20000
}

total_harga = sum(harga_belanja.values())

print("3. Dictionary:")
print("Total harga belanjaan: Rp", total_harga)
print()


# 4. Fungsi
def hitung_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

luas, keliling = hitung_persegi_panjang(5, 3)
print("4. Fungsi:")
print("Luas: ", luas)
print("Keliling: ", keliling)
print()


# 5. Percabangan
usia = int(input("Masukkan usia Anda: "))

print("5. Percabangan:")
if 0 <= usia <= 13:
    print("Kategori: Anak")
elif 14 <= usia <= 24:
    print("Kategori: Remaja")
elif 25 <= usia <= 49:
    print("Kategori: Dewasa")
elif usia >= 50:
    print("Kategori: Lansia")
else:
    print("Usia tidak valid")