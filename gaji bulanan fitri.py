# Program Hitung Gaji Bulanan

def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0
    for jam in jam_kerja_per_hari:
        if jam > 8:
            lembur = jam - 8
            total_gaji += (8 * tarif_per_jam) + (lembur * 1.5 * tarif_per_jam)
        else:
            total_gaji += jam * tarif_per_jam
    return total_gaji

tarif = int(input("Masukkan tarif gaji per jam: "))
hari = int(input("Masukkan jumlah hari kerja: "))

jam_kerja = []
for i in range(hari):
    jam = int(input(f"Jam kerja hari ke-{i+1}: "))
    jam_kerja.append(jam)

total = hitung_gaji(tarif, jam_kerja, hari)
print("Total gaji bulanan: Rp", total)