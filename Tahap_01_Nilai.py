print("================================================== ")
print("\n=== PROGRAM SISTEM MANAJEMEN NILAI MAHASISWA ===")
print("\n===----------Rahmadi_552012105009 -----------===")

#Tahap Desain 1: Identifikasi Fitur Minimum
#Studi Kasus: Sistem Manajemen Nilai Mahasiswa
NAMA_FILE = "hasil.txt"
data_mahasiswa = {}  # Dictionary -> Data In-Memory


# ================= MODUL UI =================
#Untuk menampilkan pilihan Menu 
def tampilkan_menu():

    print("================================================== ")
    print("\n=== SISTEM MANAJEMEN NILAI MAHASISWA ===")
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Semua Data")
    print("3. Cari Data (Searching)")
    print("4. Urutkan Data (Sorting)")
    print("5. Statistik Nilai")
    print("6. Simpan ke File")
    print("7. Keluar")
    print("=" * 41)


# ================= MODUL PERSISTENSI (FILE I/O) =================
#Untuk Membaca isi file saat program pertama kali dijalankan,
def muat_data():

    try:

        with open(NAMA_FILE, "r") as f:
            for baris in f:
                baris = baris.strip()

                if not baris:
                    continue

                nim, nama, nilai = baris.split(",")
                data_mahasiswa[nim] = {"nama": nama, "nilai": float(nilai)}
       

    except FileNotFoundError:
        print(f">> File '{NAMA_FILE}' belum ditemukan. Memulai dengan data kosong.")

    except Exception as e:
        print(f">> ERROR saat memuat data: {e}")



#Unruk Menulis seluruh isi dictionary ke file agar data tidak hilang saat program ditutup.
def simpan_data():

    try:
        with open(NAMA_FILE, "w") as f:
            for nim, info in data_mahasiswa.items():

                f.write(f"{nim},{info['nama']},{info['nilai']}\n")
        print(f">> Data berhasil disimpan ke '{NAMA_FILE}'.")

    except Exception as e:
        print(f">> ERROR saat menyimpan file: {e}")


# ================= MODUL INPUT (KOLEKSI) =================
#Untuk Meminta input data mahasiswa baru dan menyimpannya ke dictionary.
def input_data():
    
    try:
        nim = input("Masukkan NIM: ")

        if nim in data_mahasiswa:
           print(f">> ERROR: Data dengan NIM '{nim}' sudah ada (atas nama {data_mahasiswa[nim]['nama']}).")
           return
        
        nama = input("Masukkan Nama: ")
        nilai = float(input("Masukkan Nilai (0-100): "))

        if nilai < 0 or nilai > 100:
            print(">> ERROR: Nilai harus di antara 0 dan 100!")

            return

        data_mahasiswa[nim] = {"nama": nama, "nilai": nilai}
        print(f">> Data '{nama}' berhasil ditambahkan.")

    except ValueError:
        print(">> ERROR: Nilai harus berupa angka!")


# ================= MODUL PROSES (LOGIKA) =================
#Untuk Menampilkan seluruh isi dictionary dalam format tabel (NIM, Nama, Nilai).
def tampilkan_data():
    
    if not data_mahasiswa:
        print(">> Belum ada data tersimpan.")
        return

    print(f"\n{'NIM':<10}{'Nama':<15}{'Nilai':<6}")
    print("-" * 31)

    for nim, info in data_mahasiswa.items():
        print(f"{nim:<10}{info['nama']:<15}{info['nilai']:<6}")



#Untuk Mencari satu data mahasiswa berdasarkan NIM yang diketik user (Searching).
def cari_data():
   
    nim = input("Masukkan NIM yang dicari: ")

    if nim in data_mahasiswa:

        info = data_mahasiswa[nim]
        print(f">> Ditemukan -> {nim} | {info['nama']} | Nilai: {info['nilai']}")

    else:
        print(">> Data dengan NIM tersebut tidak ditemukan.")



#Untuk Mengurutkan data berdasarkan pilihan user: NIM (A-Z)
#atau Nilai (tertinggi-terendah), menggunakan algoritma Bubble Sort
def urutkan_data():
   
    if not data_mahasiswa:
        print(">> Belum ada data untuk diurutkan.")
        return

    print("Urutkan berdasarkan:")
    print("1. NIM (A-Z)")
    print("2. Nilai (Tertinggi -> Terendah)")
    pilihan = input("Pilih (1/2): ")

    daftar = list(data_mahasiswa.items())
    n = len(daftar)

    # --- Bubble Sort ---
    for i in range(n - 1):
        for j in range(n - i - 1):

            if pilihan == "1":
                tertukar = daftar[j][0] > daftar[j + 1][0]

            else:
                tertukar = daftar[j][1]["nilai"] < daftar[j + 1][1]["nilai"]

            if tertukar:
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]

    print("\n>> Data setelah diurutkan:")
    for nim, info in daftar:
        print(f"   {nim} | {info['nama']} | {info['nilai']}")



#Untuk Menghitung statistik  rata-rata, nilai tertinggi, dan nilai terendah.
def hitung_statistik():
  
    if not data_mahasiswa:
        print(">> Belum ada data untuk dihitung.")
        return

    semua_nilai = [info["nilai"] for info in data_mahasiswa.values()]
    rata = sum(semua_nilai) / len(semua_nilai)
    print(f"\n>> Rata-rata Kelas : {rata:.2f}")
    print(f">> Nilai Tertinggi : {max(semua_nilai)}")
    print(f">> Nilai Terendah  : {min(semua_nilai)}")


# ================= MODUL TERMINASI =================
#Untuk Menampilkan pesan penutup sebelum program berhenti.
def keluar():
   
    print("Program selesai. Terima Kasih")



# ================= MAIN (MANAGER) =================
#Untuk Mengatur alur program (manager): memuat data saat dibuka,
#menjalankan menu loop, dan memanggil fungsi sesuai pilihan user.
def main():

    muat_data()


    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-7): ")

        if pilihan == "1":
            input_data()

        elif pilihan == "2":
            tampilkan_data()

        elif pilihan == "3":
            cari_data()

        elif pilihan == "4":
            urutkan_data()

        elif pilihan == "5":
            hitung_statistik()

        elif pilihan == "6":
            simpan_data()

        elif pilihan == "7":
            keluar()

            break
        else:
            print("Pilihan tidak valid! Masukkan angka 1-7.")


if __name__ == "__main__":
    main()

# PENJELASAN IMPLEMENTASI 
# Program ini diimplementasikan menggunakan struktur data Dictionary untuk efisiensi akses data berbasis key (NIM).
# Logika utamanya memisahkan modul input, proses, dan persistensi untuk menjaga keterbacaan serta modularitas kode.
# Output program disajikan dalam format teks terstruktur yang memberikan umpan balik langsung kepada pengguna setiap aksi.
# Proses alur dijalankan melalui fungsi main() yang mengelola siklus menu utama hingga pengguna memilih opsi untuk keluar.
# Secara keseluruhan, program berhasil mengolah data secara dinamis dengan integrasi file I/O sebagai media penyimpanan.

#Kompleksitas
# 1. Penambahan dan penghapusan data memiliki kompleksitas O(1) karena operasi dictionary.
# 2. Operasi tampilkan data memerlukan iterasi seluruh elemen sehingga linear O(n).
# 3. Fungsi pengurutan Bubble Sort memiliki kompleksitas O(n^2) akibat proses perulangan bersarang.
# 4. Operasi pencarian data berdasarkan NIM memiliki kecepatan rata-rata konstan yaitu O(1).
# 5. Secara keseluruhan, kompleksitas dominan pada program ini adalah O(n) untuk akses linear data.