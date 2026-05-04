# =========================================================
# PROGRAM PENYELESAIAN KNAPSACK PROBLEM DENGAN BRUTE FORCE
# Tugas Besar Pra UTS - Strategi Algoritma
# =========================================================

def solve_knapsack_brute_force(weights, values, capacity, n):
    max_value = 0
    best_combination = []

    for i in range(1 << n):
        current_weight = 0
        current_value = 0
        current_items = []

        for j in range(n):
            if (i >> j) & 1:
                current_weight += weights[j]
                current_value += values[j]
                current_items.append(j + 1) 

        if current_weight <= capacity:
            if current_value > max_value:
                max_value = current_value
                best_combination = current_items

    return max_value, best_combination

def main():
    print("="*45)
    print("      PEMILIHAN BARANG BAWAAN RANSEL      ")
    print("="*45)
    print("Identitas Mahasiswa:")
    print("Nama : [Yilldiray Hastyan Mahadewa]")
    print("NIM  : [24533846]")
    print("-" * 45)

    try:
        n = int(input("Masukkan jumlah total barang: "))
        weights = []
        values = []

        for i in range(n):
            print(f"\nData Barang ke-{i+1}:")
            w = int(input(f"  Berat barang (kg): "))
            v = int(input(f"  Nilai/Harga barang: "))
            weights.append(w)
            values.append(v)

        capacity = int(input("\nMasukkan Kapasitas Maksimal Ransel: "))

        max_val, result_items = solve_knapsack_brute_force(weights, values, capacity, n)

        print("\n" + "="*45)
        print("                HASIL ANALISIS               ")
        print("="*45)
        print(f"Total Nilai Maksimum  : {max_val}")
        print(f"Item yang harus dibawa: Barang nomor {result_items}")
        print(f"Status                : Solusi Optimal Ditemukan")
        print("="*45)

    except ValueError:
        print("\nKesalahan: Input harus berupa angka!")

if __name__ == "__main__":
    main()