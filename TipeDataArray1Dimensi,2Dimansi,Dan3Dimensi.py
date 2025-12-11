#Tipe data array merupakan kumpulan data yang tersusun dalam satu daftar.
#ARRAY 1D :
#kumpulan data dalam satu baris saja
angka = [5, 10, 20, 30, 40]
angka[4] = 35
angka.append(40)
angka.remove(5)
print (angka)

#ARRAY 2D :
#Array di dalam array; beebentuk seperti tabel, ada baris dan kolom.
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
print (matrix[0][2])

#ARRAY 3D
#Array di dalam array, yang berisi array lagi.
array3d = [
    [
        [1, 2, 3], #baris 0
        [4, 5, 6]  #baris 1
    ],
    [
        [7, 8, 9], #baris 0
        [10, 11, 12] #baris 1
    ]
]
print(array3d)