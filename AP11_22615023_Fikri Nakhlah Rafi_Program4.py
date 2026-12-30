# Nama : Fikri Nakhlah Rafi
# NIM : 22615023
# Kelas : A/STI

# data 1

nim = input("Masukkan NIM: ")
semester = input("Masukkan semester: ")
kelas = input("Masukkan kelas: ")

kesalahan = []

if len(nim) != 7 or not nim.isdigit():
    kesalahan.append("NIM harus tepat 7 angka")

if not semester.isdigit() or not (1 <= int(semester) <= 14):
    kesalahan.append("Semester harus 1 sampai 14")

if kelas.upper() not in ["A", "B", "C"]:
    kesalahan.append("Kelas harus A, B, atau C")

if len(kesalahan) == 0:
    print("Data diterima")
else:
    for pesan in kesalahan:
        print(pesan)

# data 2

nim_2 = input("Masukkan NIM: ")
semester_2 = input("Masukkan semester: ")
kelas_2 = input("Masukkan kelas: ")

kesalahan_2 = []

if len(nim_2) != 7 or not nim_2.isdigit():
    kesalahan_2.append("NIM harus tepat 7 angka")

if not semester_2.isdigit() or not (1 <= int(semester_2) <= 14):
    kesalahan_2.append("Semester harus 1 sampai 14")

if kelas_2.upper() not in ["A", "B", "C"]:
    kesalahan_2.append("Kelas harus A, B, atau C")

if len(kesalahan_2) == 0:
    print("Data diterima")
else:
    for pesan_2 in kesalahan_2:
        print(pesan_2)

# data 3

nim_3 = input("Masukkan NIM: ")
semester_3 = input("Masukkan semester: ")
kelas_3 = input("Masukkan kelas: ")

kesalahan_3 = []

if len(nim_3) != 7 or not nim_3.isdigit():
    kesalahan_3.append("NIM harus tepat 7 angka")

if not semester_3.isdigit() or not (1 <= int(semester_3) <= 14):
    kesalahan_3.append("Semester harus 1 sampai 14")

if kelas_3.upper() not in ["A", "B", "C"]:
    kesalahan_3.append("Kelas harus A, B, atau C")

if len(kesalahan_3) == 0:
    print("Data diterima")
else:
    for pesan_3 in kesalahan_3:
        print(pesan_3)

# data 4

nim_4 = input("Masukkan NIM: ")
semester_4 = input("Masukkan semester: ")
kelas_4 = input("Masukkan kelas: ")

kesalahan_4 = []

if len(nim_4) != 7 or not nim_4.isdigit():
    kesalahan_4.append("NIM harus tepat 7 angka")

if not semester_4.isdigit() or not (1 <= int(semester_4) <= 14):
    kesalahan_4.append("Semester harus 1 sampai 14")

if kelas_4.upper() not in ["A", "B", "C"]:
    kesalahan_4.append("Kelas harus A, B, atau C")

if len(kesalahan_4) == 0:
    print("Data diterima")
else:
    for pesan_4 in kesalahan_4:
        print(pesan_4)

# data 5

nim_5 = input("Masukkan NIM: ")
semester_5 = input("Masukkan semester: ")
kelas_5 = input("Masukkan kelas: ")

kesalahan_5 = []

if len(nim_5) != 7 or not nim_5.isdigit():
    kesalahan_5.append("NIM harus tepat 7 angka")

if not semester_5.isdigit() or not (1 <= int(semester_5) <= 14):
    kesalahan_5.append("Semester harus 1 sampai 14")

if kelas_5.upper() not in ["A", "B", "C"]:
    kesalahan_5.append("Kelas harus A, B, atau C")

if len(kesalahan_5) == 0:
    print("Data diterima")
else:
    for pesan_5 in kesalahan_5:
        print(pesan_5)
