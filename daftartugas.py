daftar_tugas = []
#fiturtambah_tugas
def tambah_tugas():
    while True:
        judul = input("Masukkan judul tugas: ").strip()
        if not judul:
            print("Error: Judul tugas tidak boleh kosong. Silakan coba lagi.")
        else:
            daftar_tugas.append({"judul": judul, "selesai": False})
            print(f"Tugas '{judul}' berhasil ditambahkan.")
            break
#tampilkan_tugas
def tampilkan_tugas():
    print("\n--- Daftar Tugas ---")
    if not daftar_tugas:
        print("Belum ada tugas.")
        return

    for indeks, tugas in enumerate(daftar_tugas, start=1):
        status = "[x]" if tugas["selesai"] else "[ ]"
        print(f"{indeks}. {status} {tugas['judul']}")
#tanda_tugas_selesai
def tandai_selesai():
    tampilkan_tugas()
    if not daftar_tugas:
        return
#validasi_input
    try:
        nomor = int(input("\nMasukkan nomor tugas yang sudah selesai: "))
        if 1 <= nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1]["selesai"] = True
            print(f"Tugas '{daftar_tugas[nomor - 1]['judul']}' ditandai selesai.")
        else:
            print("Error: Nomor tugas tidak valid.")
    except ValueError:
        print("Error: Masukkan angka yang valid.")
#dashboard
def main():
    while True:
        print("\n=== Aplikasi Daftar Tugas ===")
        print("1. Tambah tugas baru")
        print("2. Tampilkan daftar tugas")
        print("3. Tandai tugas selesai")
        print("4. Keluar")

        pilihan = input("Pilih menu (1 sampai 4): ").strip()
#percabangan
        if pilihan == "1":
            tambah_tugas()
        elif pilihan == "2":
            tampilkan_tugas()
        elif pilihan == "3":
            tandai_selesai()
        elif pilihan == "4":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih angka 1 sampai 4.")

if __name__ == "__main__":
    main()
