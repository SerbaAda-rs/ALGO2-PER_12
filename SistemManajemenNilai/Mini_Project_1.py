print("===== PROGRAM SISTEM NILAI MAHASISWA =====")
print("=====     Rahmadi_552010125009       =====")

#Fungsi Struktur Dasar Program
#Untuk menampilkan pilihan menu kepada user 
def tampilkan_menu():
    print("\n====== SISTEM NILAI ======")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Hapus Data")
    print("4. Keluar")




#Fungsi Tambah Data
#Untuk menambahkan data mahasiswa berupa NIM dan nilai ke dalam Dictionary
def tambah_data(data):
    nim = input("Masukkan NIM: ")

    try:
        nilai = float(input("Masukkan Nilai: "))

        data[nim] = nilai
        print("Data Berhasil Ditambahkan.")

    except ValueError:
        print("Nilai Harus Berupa ANGKA.")


#Fungsi Tampilkan Data 
#Untuk menampikan seluruh data yang telah di input oleh user dan di telah disimpan
def tampilkan_data(data):
    if not data:
        print("Data kosong.")
    
    else:
        for nim,nilai in data.items():
            print(f"{nim}:{nilai}")




#FUNGSI HAPUS DATA
#Untuk menghapus data mahasiswa berdasarkan NIM yang di masukkan oleh si user
def hapus_data(data):
    nim = input("Masukkan NIM yang akan dihapus: ")

    if nim in data:
        del data[nim]
        print("Data Berhasil Dihapus.")

    else:
        print("NIM Tidak Ditemukan.")



#Fungsi Program Utama
#Seluruh fungsi di kendalikan oleh fungsi main yang bertugas mengatur alur program melalui perulangan menu 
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
            print("Program SELESAI.")
            break 

        else:
            print("Pilihan Tidak Valid.")




main()



#Penjelasan Singkat

# Fungsi Kompleksitas 
#Tambah data memiliki kompleksitas O(1) karena penyimpanan ke dictionary dilakukan secara langsung berdasarkan key.
#Hapus data memiliki kompleksitas O(1) rata-rata karena dictionary menggunakan mekanisme hash table.
#Tampilkan data memiliki kompleksitas O(n) karena program harus mengakses dan menampilkan seluruh data mahasiswa satu per satu.         






    






