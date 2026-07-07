# Membuat dictionary
data = {
    "nama": "Andi",
    "umur": 20
}

print("Dictionary awal:")
print(data)

# =========================
# TAMBAH DATA
# =========================
data["kota"] = "Yogyakarta"
print("\nSetelah tambah data:")
print(data)

# =========================
# AKSES DATA
# =========================
print("\nAkses data:")
print(data["nama"])
print(data.get("umur"))

# =========================
# UBAH DATA
# =========================
data["umur"] = 21
print("\nSetelah ubah umur:")
print(data)

# =========================
# CEK KEY
# =========================
print("\nCek key:")
print("nama" in data)
print("alamat" in data)

# =========================
# SEMUA KEY
# =========================
print("\nSemua key:")
print(data.keys())

# =========================
# SEMUA VALUE
# =========================
print("\nSemua value:")
print(data.values())

# =========================
# KEY DAN VALUE
# =========================
print("\nKey dan value:")
print(data.items())

# =========================
# LOOPING
# =========================
print("\nLooping dictionary:")
for key, value in data.items():
    print(key, ":", value)

# =========================
# JUMLAH ELEMEN
# =========================
print("\nJumlah elemen:")
print(len(data))

# =========================
# COPY
# =========================
salinan = data.copy()
print("\nHasil copy:")
print(salinan)

# =========================
# GABUNG DICTIONARY
# =========================
dict_lain = {
    "jurusan": "Informatika"
}

data.update(dict_lain)

print("\nSetelah digabung:")
print(data)

# =========================
# HAPUS DATA
# =========================
del data["kota"]
print("\nSetelah del kota:")
print(data)

umur = data.pop("umur")
print("\nNilai yang di-pop:")
print(umur)

print("\nDictionary akhir:")
print(data)