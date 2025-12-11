#Binary Search
def binary_search(data, cari):
    kiri = 0
    kanan = len(data) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2

        if data[tengah] == cari:
            return tengah

        elif data[tengah] < cari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1

angka = [10, 20, 30, 40, 50]
print(binary_search(angka, 30))

#Interpolation Search
def interpolation_search(data, cari):
    kiri = 0
    kanan = len(data) - 1

    while kiri <= kanan and cari >= data[kiri] and cari <= data[kanan]:
        pos = kiri + ((cari - data[kiri]) * (kanan - kiri)) // (data[kanan] - data[kiri])

        if data[pos] == cari:
            return pos
        elif data[pos] < cari:
            kiri = pos + 1
        else:
            kanan = pos - 1
    return -1