from collections import deque

gudang = {
    "EL000": {"nama": "Laptop Acer", "stok": 1, "harga": 6_000_000},
    "EL001": {"nama": "Laptop Asus", "stok": 10, "harga": 7_000_000},
    "EL002": {"nama": "Mouse Logitech", "stok": 25, "harga": 150_000},
    "EL003": {"nama": "Keyboard Mechanical", "stok": 15, "harga": 450_000},
    "EL004": {"nama": "Monitor Samsung", "stok": 8, "harga": 2_500_000},
    "EL005": {"nama": "Printer Epson", "stok": 6, "harga": 1_800_000},
    "EL006": {"nama": "Flashdisk 64GB", "stok": 40, "harga": 85_000},
    "EL007": {"nama": "SSD 1TB", "stok": 12, "harga": 1_200_000},
    "EL008": {"nama": "RAM 16GB", "stok": 20, "harga": 950_000},
    "EL009": {"nama": "Webcam HD", "stok": 14, "harga": 350_000},
    "EL010": {"nama": "Speaker Bluetooth", "stok": 18, "harga": 275_000},
}

keranjang = []
riwayat_stack = []
antrean = deque()

class Node:
    def __init__(self, harga, kode):
        self.left = None
        self.right = None
        self.val = harga
        self.kode = [kode]

class BST:
    def __init__(self):
        self.root = None

    def _insert(self, node, harga, kode):
        if node is None:
            return Node(harga, kode)

        if harga < node.val:
            node.left = self._insert(node.left, harga, kode)

        elif harga > node.val:
            node.right = self._insert(node.right, harga, kode)

        else:
            node.kode.append(kode)

        return node

    def insert(self, harga, kode):
        self.root = self._insert(self.root, harga, kode)

    def _search(self, node, harga):
        if node is None:
            return None

        if harga == node.val:
            return node.kode

        return self._search(
            node.left if harga < node.val else node.right,
            harga
        )

    def search(self, harga):
        return self._search(self.root, harga)

    def _range_search(self, node, lo, hi, hasil):
        if node is None:
            return

        if lo < node.val:
            self._range_search(node.left, lo, hi, hasil)

        if lo <= node.val <= hi:
            hasil.extend(node.kode)

        if node.val < hi:
            self._range_search(node.right, lo, hi, hasil)

    def range_search(self, lo, hi):
        hasil = []
        self._range_search(self.root, lo, hi, hasil)
        return hasil

bst = BST()

for kode, info in gudang.items():
    bst.insert(info["harga"], kode)

def hitung_total(keranjang, index=0):
    if index >= len(keranjang):
        return 0

    _, _, harga, jumlah = keranjang[index]

    return (harga * jumlah) + hitung_total(keranjang, index + 1)

SEP = "=" * 78

def lihatbarang(x):
    print(SEP)

    print(
        f"|| {'No':<4}|| {'Kode':<8}|| {'Nama Barang':<26}|| {'Stok':>6}|| {'Harga':>14} ||"
    )

    print(SEP)

    for j, kode in enumerate(x):
        b = x[kode]

        print(
            f"|| {j:<4}|| {kode:<8}|| {b['nama']:<26}|| {b['stok']:>6}|| {b['harga']:>14,} ||"
        )

    print(SEP)

def tampil_keranjang():
    print("\n" + "─" * 78)

    print(f"  {'KERANJANG BELANJA':^74}")

    print("─" * 78)

    if not keranjang:
        print("  (kosong)")
        print("─" * 78)
        return

    print(
        f"  {'No':<4} {'Kode':<8} {'Nama':<26} {'Harga':>12} {'Qty':>5} {'Subtotal':>14}"
    )

    print("─" * 78)

    for j, (kode, nama, harga, jumlah) in enumerate(keranjang):
        print(
            f"  {j:<4} {kode:<8} {nama:<26} {harga:>12,} {jumlah:>5} {harga * jumlah:>14,}"
        )

    print("─" * 78)

    total = hitung_total(keranjang)

    print(f"  {'TOTAL (rekursi)':>57}  {total:>14,}")

    print("─" * 78)

def tambah_ke_keranjang():
    lihatbarang(gudang)

    lis = list(gudang)

    while True:
        try:
            no = int(input("\nMasukkan no barang (-1 untuk batal): "))

        except ValueError:
            print("  Masukan harus angka!")
            continue

        if no == -1:
            break

        if no < 0 or no >= len(lis):
            print(f"  No barang tidak valid (0–{len(lis)-1})")
            continue

        kode = lis[no]

        info = gudang[kode]

        sudah = next(
            (
                item[3]
                for item in keranjang
                if item[0] == kode
            ),
            0
        )

        tersedia = info["stok"] - sudah

        if tersedia <= 0:
            print(
                f"  Stok '{info['nama']}' sudah habis / sudah maksimal di keranjang."
            )

            if input("  Pilih barang lain? (y/n): ").strip().lower() != "y":
                break

            continue

        try:
            jml = int(
                input(f"  Jumlah (tersedia: {tersedia}): ")
            )

        except ValueError:
            print("  Masukan harus angka!")
            continue

        if jml <= 0:
            print("  Jumlah harus lebih dari 0!")
            continue

        if jml > tersedia:
            print(f"  Stok tidak cukup, tersedia: {tersedia}")
            continue

        cek = False

        for item in keranjang:
            if item[0] == kode:
                item[3] += jml
                cek = True
                break

        if not cek:
            keranjang.append(
                [
                    kode,
                    info["nama"],
                    info["harga"],
                    jml
                ]
            )

        print(f"  {info['nama']} x{jml} ditambahkan ke keranjang.")

        tampil_keranjang()

        if input("  Tambah barang lagi? (y/n): ").strip().lower() != "y":
            break

def checkout():
    if not keranjang:
        print("  Keranjang kosong!")
        return

    tampil_keranjang()

    total = hitung_total(keranjang)

    print(f"\n  Total belanja: Rp {total:,}")

    if input("  Konfirmasi pembayaran? (y/n): ").strip().lower() != "y":
        print("  Checkout dibatalkan.")
        return

    for kode, _, _, jumlah in keranjang:
        gudang[kode]["stok"] -= jumlah

    transaksi = {
        "items": [item[:] for item in keranjang],
        "total": total,
    }

    riwayat_stack.append(transaksi)

    antrean.append(transaksi)

    print(f"\n  Checkout berhasil! Total Rp {total:,}")

    print(
        f"  Pesanan masuk antrean admin (posisi ke-#{len(antrean)})."
    )

    keranjang.clear()

def undo_transaksi():
    if not riwayat_stack:
        print("  Tidak ada transaksi yang bisa di-undo.")
        return

    terakhir = riwayat_stack.pop()

    for kode, nama, harga, jumlah in terakhir["items"]:
        gudang[kode]["stok"] += jumlah

    temp = deque()

    dihapus = False

    while antrean:
        t = antrean.popleft()

        if t is terakhir and not dihapus:
            dihapus = True

        else:
            temp.append(t)

    antrean.extend(temp)

    print("\n  Undo transaksi berhasil!")

    print("  Barang yang dikembalikan ke gudang:")

    for kode, nama, harga, jumlah in terakhir["items"]:
        print(
            f"    [{kode}] {nama} x{jumlah}  →  stok sekarang: {gudang[kode]['stok']}"
        )

def proses_antrean():
    if not antrean:
        print("  Antrean kosong.")
        return

    pesanan = antrean.popleft()

    print("\n  ─── MEMPROSES PESANAN ───────────────────────────────────────")

    for kode, nama, harga, jumlah in pesanan["items"]:
        print(
            f"    [{kode}] {nama:<26} x{jumlah}  Rp {harga * jumlah:,}"
        )

    print(f"    {'Total':>42}  Rp {pesanan['total']:,}")

    print(
        f"  Pesanan selesai diproses. Sisa antrean: {len(antrean)}"
    )

def lihat_antrean():
    print(f"\n  Antrean saat ini: {len(antrean)} pesanan")

    for i, t in enumerate(antrean, 1):
        print(
            f"  #{i}  Total Rp {t['total']:,}  |  {len(t['items'])} jenis barang"
        )

def cari_harga_bst():
    print("\n  1. Cari harga tepat")
    print("  2. Cari range harga")

    pilihan = input("  Pilih: ").strip()

    def tampil_hasil(kode_list):
        if not kode_list:
            print("  Tidak ada barang ditemukan.")
            return

        print(
            f"  {'Kode':<8} {'Nama':<26} {'Harga':>14} {'Stok':>6}"
        )

        print("  " + "─" * 58)

        for kode in kode_list:
            b = gudang[kode]

            print(
                f"  {kode:<8} {b['nama']:<26} {b['harga']:>14,} {b['stok']:>6}"
            )

    if pilihan == "1":
        try:
            harga = int(input("  Masukkan harga: "))

        except ValueError:
            print("  Masukan harus angka!")
            return

        hasil = bst.search(harga)

        print(f"\n  Hasil pencarian harga Rp {harga:,}:")

        tampil_hasil(hasil or [])

    elif pilihan == "2":
        try:
            lo = int(input("  Harga minimum: "))
            hi = int(input("  Harga maksimum: "))

        except ValueError:
            print("  Masukan harus angka!")
            return

        hasil = bst.range_search(lo, hi)

        print(
            f"\n  Barang dengan harga Rp {lo:,} - Rp {hi:,}:"
        )

        tampil_hasil(hasil)

    else:
        print("  Pilihan tidak valid.")

def menu():
    while True:
        print("\n" + SEP)

        print(f"{'NusaArt – Sistem Kasir':^78}")

        print(SEP)

        print("  [1] Lihat Barang Gudang")
        print("  [2] Tambah ke Keranjang")
        print("  [3] Lihat Keranjang")
        print("  [4] Checkout")
        print("  [5] Undo Transaksi")
        print("  [6] Proses Antrean Admin")
        print("  [7] Lihat Antrean")
        print("  [8] Cari Barang berdasarkan Harga")
        print("  [0] Keluar")

        print(SEP)

        pilihan = input("  Pilih menu: ").strip()

        if pilihan == "1":
            lihatbarang(gudang)

        elif pilihan == "2":
            tambah_ke_keranjang()

        elif pilihan == "3":
            tampil_keranjang()

        elif pilihan == "4":
            checkout()

        elif pilihan == "5":
            undo_transaksi()

        elif pilihan == "6":
            proses_antrean()

        elif pilihan == "7":
            lihat_antrean()

        elif pilihan == "8":
            cari_harga_bst()

        elif pilihan == "0":
            print("\n  Terima kasih! Sampai jumpa.\n")
            break

        else:
            print("  Pilihan tidak valid!")

menu()