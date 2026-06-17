from konversi_nilai import*

jumlah_mahasiswa = int(input("Masukan jumlah mahasiswa: "))
print()
ipk_kelas = 0

for i in range(1, jumlah_mahasiswa + 1):
    nilai_keseluruhan = 0
    Total_sks = 0

    mahasiswa_ke = input(f"Nama mahasiswa ke-{i}: ")
    jumlah_matkul = int(input("Masukan jumlah mata kuliah: "))
    print()

    for j in range(1, jumlah_matkul +1 ):
        matkul_ke = input(f"Mata kuliah ke-{j}: ")
        Sks = int(input("Masukan jumlah sks: "))
        Total_sks += Sks

        Nilai = input("Nilai (A, B, C, D, E): ").upper()
        print()
        ipk = konversi_nilai(Nilai) * Sks
        nilai_keseluruhan += ipk

    ipk_mahasiswa = nilai_keseluruhan / Total_sks
    print(f"IPK {mahasiswa_ke}: {ipk_mahasiswa:.2f}")
    print()

    ipk_kelas += ipk_mahasiswa    

IPk_akhir_kelas = ipk_kelas/ jumlah_mahasiswa
print(f"IPK rata-rata kelas: {IPk_akhir_kelas:.2f}")








