print("===== PROGRAM SISTEM NILAI MAHASISWA =====")
print("=====     Rahmadi_552010125009       =====")


# Fungsi Struktur Dasar Program
#Berfungsi untuk menampilkan daftar menu yang dapat dipilih oleh user 
def tampilkan_menu():
    print("\n====== SISTEM NILAI ======")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Cari Data")
    print("5. Hitung Rata-rata")
    print("6. Keluar")


# Fungsi Tambah Data
#Berfungsi untuk menambahkan data mahasiswa berupa NIM dan nilai ke dalam dictionary serta melakukan validasi agar NIM tidak duplikat
def tambah_data(data):
    nim = input("Masukkan NIM: ")

    # Validasi NIM tidak boleh duplikat
    if nim in data:
        print("NIM sudah terdaftar!")
        return

    try:
        nilai = float(input("Masukkan Nilai: "))
        data[nim] = nilai
        print("Data Berhasil Ditambahkan.")

    except ValueError:
        print("Nilai Harus Berupa ANGKA.")


# Fungsi Tampilkan Data
#Berfungsi menampilkan seluruh data mahasiswa yang tersimpan pada dictionary
def tampilkan_data(data):
    if not data:
        print("Data kosong.")

    else:
        print("\nDaftar Nilai Mahasiswa")
        for nim, nilai in data.items():
            print(f"NIM: {nim} | Nilai: {nilai}")


# Fungsi Hapus Data
#Berfungsi menghapus data mahasiswa berdasarkan NIM yng dimasukkan oleh user
def hapus_data(data):
    nim = input("Masukkan NIM yang akan dihapus: ")

    if nim in data:
        del data[nim]
        print("Data Berhasil Dihapus.")

    else:
        print("NIM Tidak Ditemukan.")


# Fungsi Cari Data
#Berfungsi mencari dan menampilkan data mahasiswa berdasarkan NIM 
def cari_data(data):
    nim = input("Masukkan NIM yang dicari: ")

    if nim in data:
        print(f"NIM: {nim} | Nilai: {data[nim]}")
    else:
        print("NIM Tidak Ditemukan.")


# Fungsi Hitung Rata-rata
#Berfungsi menghitung dan menampilkan rata rata nilai dari seluruh mahasiswa yang tersimpan
def hitung_rata_rata(data):
    if not data:
        print("Belum ada data.")
    else:
        rata_rata = sum(data.values()) / len(data)
        print(f"Rata-rata Nilai = {rata_rata:.2f}")


#Fungsi Menyimpan Hasil Rata-rata
#Berfungsi menyimpan seluruh data mahasiswa dan rata rata nilai ke dalam file hasil.txt saat program selesai
def simpan_hasil(data):

    with open("hasil.txt", "w")as file:

        file.write("====== Laporan Nilai Mahasiswa ======\n")
        file.write("------------------------------------\n\n")
                   
        if not data:
            file.write("Data kosong.")

        else:
           
            for nim, nilai in data.items():
                file.write(f"NIM: {nim} | Nilai: {nilai}\n")

            rata_rata = sum(data.values()) / len(data)
            file.write(f"\nRata-rata Nilai = {rata_rata:.2f}\n")



    

# Fungsi Program Utama
#Berfungsi sebagai kontrol program yang mengatur alur melu dan memanggil funsi fungsi lainnya sesusai pilihan user
def main():
    data = {}

    while True:
        tampilkan_menu()
        pilihan = input("Pilih Menu: ")

        if pilihan == "1":
            tambah_data(data)

        elif pilihan == "2":
            tampilkan_data(data)

        elif pilihan == "3":
            hapus_data(data)

        elif pilihan == "4":
            cari_data(data)

        elif pilihan == "5":
            hitung_rata_rata(data)

        elif pilihan == "6":
            simpan_hasil(data)
            print("Data berhasil di simpan ke file hasil.txt")
            print("Program SELESAI.")
            break

        else:
            print("Pilihan Tidak Valid.")


main()

#Penjelan singkat

# Program ini menggunakan struktur modular dengan beberapa fungsi.
# Penyimpanan data menggunakan dictionary untuk akses yang efisien.
# Operasi tambah, cari, dan hapus data memiliki kompleksitas O(1).
# Operasi tampilkan data dan hitung rata-rata memiliki kompleksitas O(n).
# Hasil laporan otomatis disimpan ke file hasil.txt saat program ditutup.
