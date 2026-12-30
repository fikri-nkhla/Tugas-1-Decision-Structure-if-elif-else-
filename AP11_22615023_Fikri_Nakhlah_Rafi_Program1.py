# Nama : Fikri Nakhlah Rafi
# NIM : 22615023
# Kelas : A/STI

# data 1

pemakaian = int(input("Masukkan pemakaian air (m³): "))

if pemakaian <= 10:
    tagihan = pemakaian * 3000
elif pemakaian <= 20:
    tagihan = (10 * 3000) + ((pemakaian - 10) * 4000)
else:
    tagihan = (10 * 3000) + (10 * 4000) + ((pemakaian - 20) * 5500)

print("Total tagihan air: Rp", tagihan)

# data 2

pemakaian_2 = int(input("Masukkan pemakaian air (m³): "))

if pemakaian_2 <= 10:
    tagihan_2 = pemakaian_2 * 3000
elif pemakaian_2 <= 20:
    tagihan_2 = (10 * 3000) + ((pemakaian_2 - 10) * 4000)
else:
    tagihan_2 = (10 * 3000) + (10 * 4000) + ((pemakaian_2 - 20) * 5500)

print("Total tagihan air: Rp", tagihan_2)

# data 3

pemakaian_3 = int(input("Masukkan pemakaian air (m³): "))

if pemakaian_3 <= 10:
    tagihan_3 = pemakaian_3 * 3000
elif pemakaian_3 <= 20:
    tagihan_3 = (10 * 3000) + ((pemakaian_3 - 10) * 4000)
else:
    tagihan_3 = (10 * 3000) + (10 * 4000) + ((pemakaian_3 - 20) * 5500)

print("Total tagihan air: Rp", tagihan_3)

# data 4

pemakaian_4 = int(input("Masukkan pemakaian air (m³): "))

if pemakaian_4 <= 10:
    tagihan_4 = pemakaian_4 * 3000
elif pemakaian_4 <= 20:
    tagihan_4 = (10 * 3000) + ((pemakaian_4 - 10) * 4000)
else:
    tagihan_4 = (10 * 3000) + (10 * 4000) + ((pemakaian_4 - 20) * 5500)

print("Total tagihan air: Rp", tagihan_4)

# data 5

pemakaian_5 = int(input("Masukkan pemakaian air (m³): "))

if pemakaian_5 <= 10:
    tagihan_5 = pemakaian_5 * 3000
elif pemakaian_5 <= 20:
    tagihan_5 = (10 * 3000) + ((pemakaian_5 - 10) * 4000)
else:
    tagihan_5 = (10 * 3000) + (10 * 4000) + ((pemakaian_5 - 20) * 5500)

print("Total tagihan air: Rp", tagihan_5)