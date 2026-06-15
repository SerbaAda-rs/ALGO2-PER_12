# ==========================================
# SISTEM MANAJEMEN INVENTORI "NAUGHTY LOVE"
# ==========================================

# Data in-memory menyimpan daftar produk dalam bentuk List of Dictionaries
katalog_produk = []
NAMA_FILE = "produk_naughty.txt"

def muat_data_dari_file():
    #mambaca data dari file teks saat program mulai

    try:
        with open(NAMA_FILE, 'r') as file:
            for baris in file:
                data = baris.strip().split('|')

                #untuk memisahkan teks berdasarkan tanda'|'
                
                if len(data) == 4:
                    produk = {
                        'nama': data[0],
                        'ukuran': data[1],
                        'harga': int (data[2]),
                        'stok': int (data[3])
                    }

                    katalog_produk.append(produk)
        
        print(f"Data stok sebelumnnya berhasil dimuat dari '{NAMA_FILE}'.")
    except FileNotFoundError:
        print(f"INFO: FILE '{NAMA_FILE}' BELUM ADA. MEMULAI GUDANG KOSONG BARU.")



def simpan_data_ke_file():

    try:
        with open(NAMA_FILE,'w') as file:
            for produk in katalog_produk:
                #untuk menulis nama ,ukuran,harga dan stok
                baris_data = f"{produk['nama']}|{produk ['ukuran']}|{produk['harga']}|{produk['stok']}\n"
                file.write(baris_data) 

        print(f"\nPENTING: Data stok dan produk berhasil disimpan otomatis ke file '{NAMA_FILE}'.")
        
    except Exception as file:
        print(f"\n Terjadi Kesalahan Saat Menyimpan Data: {file}")





def tampilkan_menu():
    """Fungsi (UI) untuk menampilkan pilihan menu utama."""
    print("====     MINI PROJECT     ====")
    print("==== Rahmadi_552010125009 ====")
    print("\n" + "="*40)
    print("  MENU INVENTORI NAUGHTY LOVE ")
    print("="*40)
    print("1. Tambah Produk Baru (Create)")
    print("2. Lihat Katalog Produk (Read)")
    print("3. Perbarui Stok/Harga (Update)")
    print("4. Hapus Produk (Delete)")
    print("5. Cari Produk (Linear Search)")
    print("6. Urutkan Berdasarkan Stok (Bubble Sort)")
    print("0. Keluar")
    print("="*40)

def tambah_produk():
    """Modul Create: Menambahkan artikel baju baru."""
    print("\n--- TAMBAH PRODUK BARU ---")
    nama = input("Masukkan Nama Artikel Baju : ")
    ukuran = input("Masukkan Ukuran (S/M/L/XL) : ")
    
    # Exception Handling: Mencegah program crash jika user memasukkan huruf di form angka
    try:
        harga = int(input("Masukkan Harga (Rp)        : "))
        stok = int(input("Masukkan Jumlah Stok       : "))
        
        # Menyimpan data dalam format Dictionary
        produk_baru = {
            'nama': nama,
            'ukuran': ukuran.upper(),
            'harga': harga,
            'stok': stok
        }
        katalog_produk.append(produk_baru)
        print(f"✅ Berhasil! '{nama}' (Ukuran: {ukuran.upper()}) ditambahkan ke gudang.")
    except ValueError:
        print("❌ Error: Harga dan Stok harus berupa angka yang valid!")

def lihat_katalog(data=None):
    """Modul Read: Menampilkan daftar produk. Menerima parameter opsional untuk data yang sudah diurutkan."""
    print("\n--- KATALOG PRODUK NAUGHTY LOVE ---")
    
    data_tampil = data if data is not None else katalog_produk
    
    if len(data_tampil) == 0:
        print("Gudang saat ini masih kosong.")
        return

    print("-" * 65)
    print(f"| {'No':<3} | {'Nama Artikel':<20} | {'Ukuran':<6} | {'Harga':<10} | {'Stok':<5} |")
    print("-" * 65)
    
    for i, produk in enumerate(data_tampil):
        print(f"| {i+1:<3} | {produk['nama']:<20} | {produk['ukuran']:<6} | Rp {produk['harga']:<7} | {produk['stok']:<5} |")
    print("-" * 65)

def perbarui_stok():
    """Modul Update: Memperbarui data stok atau harga."""
    print("\n--- PERBARUI DATA PRODUK ---")
    lihat_katalog()
    if not katalog_produk: return

    try:
        indeks = int(input("Pilih Nomor Produk yang akan diupdate: ")) - 1
        
        if 0 <= indeks < len(katalog_produk):
            print(f"Mengedit: {katalog_produk[indeks]['nama']}")
            stok_baru = int(input("Masukkan Stok Baru   : "))
            harga_baru = int(input("Masukkan Harga Baru  : "))
            
            katalog_produk[indeks]['stok'] = stok_baru
            katalog_produk[indeks]['harga'] = harga_baru
            print("✅ Data produk berhasil diperbarui!")
        else:
            print("❌ Error: Nomor produk tidak ditemukan.")
    except ValueError:
        print("❌ Error: Input harus berupa angka.")

def hapus_produk():
    """Modul Delete: Menghapus produk dari sistem."""
    print("\n--- HAPUS PRODUK ---")
    lihat_katalog()
    if not katalog_produk: return

    try:
        indeks = int(input("Pilih Nomor Produk yang akan dihapus: ")) - 1
        
        if 0 <= indeks < len(katalog_produk):
            produk_terhapus = katalog_produk.pop(indeks)
            print(f"🗑️ Sukses! '{produk_terhapus['nama']}' berhasil dihapus permanen.")
        else:
            print("❌ Error: Nomor produk tidak ditemukan.")
    except ValueError:
        print("❌ Error: Input harus berupa angka.")

def cari_produk():
    """Modul Searching: Mencari produk menggunakan Linear Search."""
    print("\n--- PENCARIAN PRODUK ---")
    if not katalog_produk:
        print("Gudang kosong, tidak ada yang bisa dicari.")
        return

    kata_kunci = input("Masukkan nama artikel baju yang dicari: ").lower()
    hasil_cari = []

    # Implementasi Algoritma Linear Search
    for produk in katalog_produk:
        if kata_kunci in produk['nama'].lower():
            hasil_cari.append(produk)

    if hasil_cari:
        print("\n🔍 Ditemukan produk berikut:")
        lihat_katalog(hasil_cari)
    else:
        print(f"❌ Produk dengan nama '{kata_kunci}' tidak ditemukan di gudang.")

def urutkan_data():
    """Modul Sorting: Mengurutkan produk berdasarkan stok (Kecil ke Besar) dengan Bubble Sort."""
    print("\n--- MENGURUTKAN PRODUK (BUBBLE SORT) ---")
    if len(katalog_produk) < 2:
        print("Data terlalu sedikit untuk diurutkan. Silakan tambah produk terlebih dahulu.")
        return

    # Membuat salinan data agar data asli tidak berubah urutannya di memory utama (opsional, tapi baik untuk UI)
    data_urut = katalog_produk.copy()
    n = len(data_urut)

    # Implementasi Algoritma Bubble Sort
    for i in range(n):
        for j in range(0, n - i - 1):
            # Cek jika stok indeks saat ini LEBIH BESAR dari stok indeks berikutnya
            if data_urut[j]['stok'] > data_urut[j + 1]['stok']:
                # Lakukan pertukaran (Swap)
                data_urut[j], data_urut[j + 1] = data_urut[j + 1], data_urut[j]
    
    print("✅ Berhasil diurutkan berdasarkan STOK PALING SEDIKIT hingga TERBANYAK:")
    lihat_katalog(data_urut)

def main():
    """Fungsi utama (Manager) yang mengontrol alur navigasi loop."""
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-6): ")

        if pilihan == '1':
            tambah_produk()
        elif pilihan == '2':
            lihat_katalog()
        elif pilihan == '3':
            perbarui_stok()
        elif pilihan == '4':
            hapus_produk()
        elif pilihan == '5':
            cari_produk()
        elif pilihan == '6':
            urutkan_data()
        elif pilihan == '0':


            simpan_data_ke_file()
            print("\nTerima kasih telah menggunakan Sistem Naughty Love. Sampai jumpa! 👋")
            break  # Menghentikan perulangan dan mematikan program
        else:
            print("❌ Pilihan tidak valid. Silakan pilih angka 0 hingga 6.")

# Titik awal eksekusi program
if __name__ == "__main__":
    muat_data_dari_file() #memacaa data lama dari file
    main()