# ============================================================
#   NamaProgram: IMPLEMENTASI_SEARCHING
#   Nama: CandraKirana
#   NIM : 301250013
#   Tanggal:03052026
#   NamaFile: tugas5_301250013_CandraKirana_Tugas_Algo2_03052026.py
# ============================================================

# Data 20 elemen
data = [45, 12, 78, 34, 90, 23, 56, 11, 67, 89,
        3,  44, 71, 28, 55, 99, 16, 38, 82, 60]


def linear_search(data, target):
    """
    Linear Search: nyari satu-satu dari kiri ke kanan.
    Balik index ditemukan + jumlah langkah.
    """
    langkah = 0
    for i in range(len(data)):
        langkah += 1
        if data[i] == target:
            return i, langkah
    return -1, langkah


def binary_search(data, target):
    """
    Binary Search: bagi dua terus, tapi data HARUS sudah terurut.
    Balik index ditemukan + jumlah langkah.
    """
    kiri = 0
    kanan = len(data) - 1
    langkah = 0

    while kiri <= kanan:
        langkah += 1
        tengah = (kiri + kanan) // 2

        if data[tengah] == target:
            return tengah, langkah
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1, langkah


def main():
    print("=" * 55)
    print("        TUGAS 5 - IMPLEMENTASI SEARCHING")
    print("=" * 55)

    data_urut = sorted(data)
    print(f"\nData asli (20 elemen) : {data}")
    print(f"Data terurut (buat BS): {data_urut}")

    target = int(input("\nMasukkan angka yang mau dicari: "))

    # Linear Search (pakai data asli)
    idx_ls, langkah_ls = linear_search(data, target)
    print(f"\n[Linear Search]")
    print(f"  Hasil  : {'Ketemu di index ' + str(idx_ls) if idx_ls != -1 else 'Tidak ketemu'}")
    print(f"  Langkah: {langkah_ls} langkah")

    # Binary Search (pakai data terurut)
    idx_bs, langkah_bs = binary_search(data_urut, target)
    print(f"\n[Binary Search]")
    print(f"  Hasil  : {'Ketemu di index ' + str(idx_bs) + ' (dari data terurut)' if idx_bs != -1 else 'Tidak ketemu'}")
    print(f"  Langkah: {langkah_bs} langkah")

    # Perbandingan
    print(f"\n[Perbandingan]")
    print(f"  Linear Search : {langkah_ls} langkah")
    print(f"  Binary Search : {langkah_bs} langkah")
    selisih = langkah_ls - langkah_bs
    if selisih > 0:
        print(f"  Kesimpulan: Binary Search lebih efisien, hemat {selisih} langkah!")
    elif selisih < 0:
        print(f"  Kesimpulan: Linear Search lebih cepat kali ini, hemat {abs(selisih)} langkah (elemen kebetulan di depan).")
    else:
        print(f"  Kesimpulan: Keduanya sama-sama butuh {langkah_ls} langkah.")


if __name__ == "__main__":
    main()
