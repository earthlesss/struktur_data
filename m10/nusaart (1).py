from collections import deque
import datetime

# ═══════════════════════════════════════════════════════════════════════════════
#  DATA GUDANG  (Langkah 1 – Dictionary)
# ═══════════════════════════════════════════════════════════════════════════════
gudang = {
    "EL000": {"nama": "Laptop Acer",        "stok": 1,  "harga": 6_000_000},
    "EL001": {"nama": "Laptop Asus",         "stok": 10, "harga": 7_000_000},
    "EL002": {"nama": "Mouse Logitech",      "stok": 25, "harga": 150_000},
    "EL003": {"nama": "Keyboard Mechanical", "stok": 15, "harga": 450_000},
    "EL004": {"nama": "Monitor Samsung",     "stok": 8,  "harga": 2_500_000},
    "EL005": {"nama": "Printer Epson",       "stok": 6,  "harga": 1_800_000},
    "EL006": {"nama": "Flashdisk 64GB",      "stok": 40, "harga": 85_000},
    "EL007": {"nama": "SSD 1TB",             "stok": 12, "harga": 1_200_000},
    "EL008": {"nama": "RAM 16GB",            "stok": 20, "harga": 950_000},
    "EL009": {"nama": "Webcam HD",           "stok": 14, "harga": 350_000},
    "EL010": {"nama": "Speaker Bluetooth",   "stok": 18, "harga": 275_000},
}

# ═══════════════════════════════════════════════════════════════════════════════
#  STRUKTUR DATA GLOBAL
# ═══════════════════════════════════════════════════════════════════════════════
keranjang     = []        # List  – Langkah 2  (item: [kode, nama, harga, qty])
riwayat_stack = []        # Stack – Langkah 3  (LIFO, untuk Undo)
antrean       = deque()   # Queue – Langkah 4  (FIFO, pesanan admin)
log_transaksi = []        # Log permanen semua transaksi


# ═══════════════════════════════════════════════════════════════════════════════
#  LANGKAH 5 – BST (Binary Search Tree berdasarkan harga)
# ═══════════════════════════════════════════════════════════════════════════════
class Node:
    def __init__(self, harga, kode):
        self.left  = None
        self.right = None
        self.val   = harga
        self.kode  = [kode]


class BST:
    def __init__(self):
        self.root = None

    def _insert(self, node, harga, kode):
        if node is None:
            return Node(harga, kode)
        if harga < node.val:
            node.left  = self._insert(node.left,  harga, kode)
        elif harga > node.val:
            node.right = self._insert(node.right, harga, kode)
        else:
            node.kode.append(kode)
        return node

    def insert(self, harga, kode):
        self.root = self._insert(self.root, harga, kode)

    def _search(self, node, harga):
        if node is None:
            return []
        if harga == node.val:
            return node.kode
        return self._search(node.left if harga < node.val else node.right, harga)

    def search(self, harga):
        return self._search(self.root, harga)

    def _range_search(self, node, lo, hi, hasil):
        if node is None:
            return
        if lo < node.val:
            self._range_search(node.left,  lo, hi, hasil)
        if lo <= node.val <= hi:
            hasil.extend(node.kode)
        if node.val < hi:
            self._range_search(node.right, lo, hi, hasil)

    def range_search(self, lo, hi):
        hasil = []
        self._range_search(self.root, lo, hi, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is None:
            return
        self._inorder(node.left, hasil)
        hasil.append((node.val, node.kode))
        self._inorder(node.right, hasil)

    def inorder(self):
        hasil = []
        self._inorder(self.root, hasil)
        return hasil


# Build BST dari data gudang
bst = BST()
for kode, info in gudang.items():
    bst.insert(info["harga"], kode)


# ═══════════════════════════════════════════════════════════════════════════════
#  LANGKAH 6 – Rekursi: hitung total harga keranjang
# ═══════════════════════════════════════════════════════════════════════════════
def hitung_total(cart, index=0):
    if index >= len(cart):
        return 0
    _, _, harga, qty = cart[index]
    return (harga * qty) + hitung_total(cart, index + 1)


# ═══════════════════════════════════════════════════════════════════════════════
#  HELPER TAMPILAN
# ═══════════════════════════════════════════════════════════════════════════════
W   = 78
SEP = "=" * W
DIV = "-" * W


def header(judul):
    print("\n" + SEP)
    print(f"  {judul}")
    print(DIV)


def rp(angka):
    """Format ribuan: 1500000 -> 'Rp 1.500.000'"""
    return f"Rp {angka:,}".replace(",", ".")


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 1 – Tampilkan Data Barang
# ═══════════════════════════════════════════════════════════════════════════════
def tampil_barang():
    header("DAFTAR BARANG GUDANG")
    print(f"  {'No':<4} {'Kode':<8} {'Nama Barang':<26} {'Stok':>6} {'Harga':>16}")
    print(DIV)
    for j, (kode, b) in enumerate(gudang.items()):
        stok_str = str(b['stok']) if b['stok'] > 0 else "HABIS"
        print(f"  {j:<4} {kode:<8} {b['nama']:<26} {stok_str:>6} {rp(b['harga']):>16}")
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 2 – Tambah Barang ke Keranjang  (Langkah 2 – List)
# ═══════════════════════════════════════════════════════════════════════════════
def tambah_ke_keranjang():
    tampil_barang()
    lis = list(gudang)

    while True:
        try:
            no = int(input("\n  No barang (-1 batal): "))
        except ValueError:
            print("  Masukan harus angka!"); continue

        if no == -1:
            break
        if no < 0 or no >= len(lis):
            print(f"  No tidak valid (0-{len(lis)-1})"); continue

        kode  = lis[no]
        info  = gudang[kode]

        # Stok efektif = stok gudang - qty yang sudah di keranjang
        sudah    = next((item[3] for item in keranjang if item[0] == kode), 0)
        tersedia = info["stok"] - sudah

        if tersedia <= 0:
            print(f"  '{info['nama']}' sudah habis / maksimal di keranjang.")
            if input("  Pilih barang lain? (y/n): ").strip().lower() != "y":
                break
            continue

        try:
            qty = int(input(f"  Jumlah (tersedia: {tersedia}): "))
        except ValueError:
            print("  Masukan harus angka!"); continue

        if qty <= 0:
            print("  Jumlah harus lebih dari 0!"); continue
        if qty > tersedia:
            print(f"  Melebihi stok, tersedia: {tersedia}"); continue

        # Update keranjang (hindari duplikat)
        cek = False
        for item in keranjang:
            if item[0] == kode:
                item[3] += qty
                cek = True
                break
        if not cek:
            keranjang.append([kode, info["nama"], info["harga"], qty])

        print(f"  + {info['nama']} x{qty} masuk keranjang.")
        _cetak_keranjang_ringkas()

        if input("  Tambah barang lagi? (y/n): ").strip().lower() != "y":
            break


def _cetak_keranjang_ringkas():
    print(f"  {DIV}")
    print(f"  {'Nama':<30} {'Qty':>5} {'Subtotal':>14}")
    for _, nama, harga, qty in keranjang:
        print(f"  {nama:<30} {qty:>5} {rp(harga*qty):>14}")
    print(f"  {'TOTAL':>37}  {rp(hitung_total(keranjang)):>14}")
    print(f"  {DIV}")


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 3 – Lihat Keranjang
# ═══════════════════════════════════════════════════════════════════════════════
def tampil_keranjang():
    header("KERANJANG BELANJA")
    if not keranjang:
        print("  Keranjang kosong.")
        print(SEP); return

    print(f"  {'No':<4} {'Kode':<8} {'Nama':<26} {'Harga':>12} {'Qty':>5} {'Subtotal':>14}")
    print(DIV)
    for j, (kode, nama, harga, qty) in enumerate(keranjang):
        print(f"  {j:<4} {kode:<8} {nama:<26} {rp(harga):>12} {qty:>5} {rp(harga*qty):>14}")
    print(DIV)
    total = hitung_total(keranjang)
    print(f"  {'TOTAL  [dihitung rekursif]':>53}  {rp(total):>14}")
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 4 – Checkout
#  (kurangi stok -> push Stack -> masuk Queue -> catat log)
# ═══════════════════════════════════════════════════════════════════════════════
def checkout():
    if not keranjang:
        print("  Keranjang kosong, tidak bisa checkout."); return

    tampil_keranjang()
    total = hitung_total(keranjang)
    print(f"\n  Total yang harus dibayar: {rp(total)}")

    if input("  Konfirmasi bayar? (y/n): ").strip().lower() != "y":
        print("  Checkout dibatalkan."); return

    # Kurangi stok gudang (baru di sini, bukan saat tambah keranjang)
    for kode, _, _, qty in keranjang:
        gudang[kode]["stok"] -= qty

    transaksi = {
        "id"    : len(log_transaksi) + 1,
        "items" : [item[:] for item in keranjang],
        "total" : total,
        "waktu" : datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "SELESAI",
    }

    riwayat_stack.append(transaksi)   # Stack – LIFO
    antrean.append(transaksi)          # Queue – FIFO
    log_transaksi.append(transaksi)    # Log permanen

    print(f"\n  Checkout berhasil!  Total: {rp(total)}")
    print(f"  Pesanan #{transaksi['id']} masuk antrean (posisi ke-{len(antrean)}).")
    keranjang.clear()


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 5 – Undo Transaksi  (Stack – LIFO)
# ═══════════════════════════════════════════════════════════════════════════════
def undo_transaksi():
    if not riwayat_stack:
        print("  Tidak ada transaksi yang bisa di-undo."); return

    t = riwayat_stack.pop()                     # LIFO: ambil transaksi terakhir

    # Kembalikan stok ke gudang
    for kode, nama, harga, qty in t["items"]:
        gudang[kode]["stok"] += qty

    # Hapus dari antrean (cari dengan referensi objek yang sama)
    tmp  = deque()
    done = False
    while antrean:
        x = antrean.popleft()
        if x is t and not done:
            done = True             # lewati -> terhapus dari antrean
        else:
            tmp.append(x)
    antrean.extend(tmp)

    t["status"] = "DIBATALKAN"     # tandai di log

    print(f"\n  Undo transaksi #{t['id']} berhasil!")
    print("  Stok dikembalikan ke gudang:")
    for kode, nama, harga, qty in t["items"]:
        print(f"    [{kode}] {nama} x{qty}  ->  stok sekarang: {gudang[kode]['stok']}")


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 6 – Tampilkan Antrean Pesanan  (Queue – FIFO)
# ═══════════════════════════════════════════════════════════════════════════════
def tampil_antrean():
    header("ANTREAN PESANAN ADMIN  [Queue - FIFO]")
    if not antrean:
        print("  Antrean kosong.")
        print(SEP); return

    print(f"  Jumlah pesanan dalam antrean: {len(antrean)}\n")
    for i, t in enumerate(antrean, 1):
        print(f"  Posisi #{i}  |  Transaksi #{t['id']}  |  {t['waktu']}  |  {rp(t['total'])}")
        for kode, nama, harga, qty in t["items"]:
            print(f"    -> [{kode}] {nama} x{qty}  ({rp(harga*qty)})")
        print()

    print(DIV)
    if input("  Proses pesanan pertama sekarang? (y/n): ").strip().lower() == "y":
        pesanan = antrean.popleft()             # FIFO: ambil yang paling awal
        print(f"  Pesanan #{pesanan['id']} selesai diproses. Sisa antrean: {len(antrean)}")
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 7 – Tampilkan Harga Barang  (BST in-order -> urut harga naik)
# ═══════════════════════════════════════════════════════════════════════════════
def tampil_harga_bst():
    header("DAFTAR HARGA BARANG  [BST - urut harga naik]")
    print(f"  {'No':<4} {'Kode':<8} {'Nama Barang':<26} {'Stok':>6} {'Harga':>16}")
    print(DIV)

    urutan = bst.inorder()          # in-order traversal -> sorted ascending
    no = 0
    for harga, kode_list in urutan:
        for kode in kode_list:
            b = gudang[kode]
            stok_str = str(b['stok']) if b['stok'] > 0 else "HABIS"
            print(f"  {no:<4} {kode:<8} {b['nama']:<26} {stok_str:>6} {rp(harga):>16}")
            no += 1
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 8 – Cari Barang
#  (nama -> linear search | harga tepat/range -> BST)
# ═══════════════════════════════════════════════════════════════════════════════
def cari_barang():
    header("CARI BARANG")
    print("  [1] Cari berdasarkan Nama           (Linear Search)")
    print("  [2] Cari berdasarkan Harga Tepat    (BST)")
    print("  [3] Cari berdasarkan Range Harga    (BST)")
    print(DIV)
    pilihan = input("  Pilih: ").strip()

    def cetak_hasil(kode_list, judul):
        print(f"\n  {judul}")
        if not kode_list:
            print("  Barang tidak ditemukan."); return
        print(f"  {'Kode':<8} {'Nama':<26} {'Stok':>6} {'Harga':>16}")
        print(DIV)
        for kode in kode_list:
            b = gudang[kode]
            stok_str = str(b['stok']) if b['stok'] > 0 else "HABIS"
            print(f"  {kode:<8} {b['nama']:<26} {stok_str:>6} {rp(b['harga']):>16}")

    if pilihan == "1":
        kata = input("  Kata kunci nama: ").strip().lower()
        hasil = [k for k, b in gudang.items() if kata in b["nama"].lower()]
        cetak_hasil(hasil, f"Hasil pencarian nama '{kata}':")

    elif pilihan == "2":
        try:
            harga = int(input("  Masukkan harga: "))
        except ValueError:
            print("  Masukan harus angka!"); return
        hasil = bst.search(harga)
        cetak_hasil(hasil, f"Barang harga tepat {rp(harga)}:")

    elif pilihan == "3":
        try:
            lo = int(input("  Harga minimum: "))
            hi = int(input("  Harga maksimum: "))
        except ValueError:
            print("  Masukan harus angka!"); return
        hasil = bst.range_search(lo, hi)
        cetak_hasil(hasil, f"Barang harga {rp(lo)} - {rp(hi)}:")

    else:
        print("  Pilihan tidak valid.")
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU 9 – Tampilkan Riwayat Transaksi
# ═══════════════════════════════════════════════════════════════════════════════
def tampil_transaksi():
    header("RIWAYAT TRANSAKSI")
    if not log_transaksi:
        print("  Belum ada transaksi.")
        print(SEP); return

    for t in log_transaksi:
        status_tag = f"[{t['status']}]"
        print(f"  #{t['id']:03}  {t['waktu']}  {status_tag:<14}  {rp(t['total']):>16}")
        for kode, nama, harga, qty in t["items"]:
            print(f"    -> [{kode}] {nama} x{qty}  =  {rp(harga*qty)}")
        print()

    print(DIV)
    selesai = [t for t in log_transaksi if t["status"] == "SELESAI"]
    batal   = [t for t in log_transaksi if t["status"] == "DIBATALKAN"]
    print(f"  Total transaksi    : {len(log_transaksi)}")
    print(f"  Transaksi selesai  : {len(selesai)}")
    print(f"  Transaksi dibatal  : {len(batal)}")
    print(f"  Total pendapatan   : {rp(sum(t['total'] for t in selesai))}")
    print(SEP)


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU UTAMA
# ═══════════════════════════════════════════════════════════════════════════════
MENU = [
    ("1", "Tampilkan Data Barang"),
    ("2", "Tambah Barang ke Keranjang"),
    ("3", "Lihat Keranjang"),
    ("4", "Checkout"),
    ("5", "Undo Transaksi                   [Stack - LIFO]"),
    ("6", "Tampilkan Antrean Pesanan        [Queue - FIFO]"),
    ("7", "Tampilkan Harga Barang           [BST - urut naik]"),
    ("8", "Cari Barang                      [Nama / BST Harga]"),
    ("9", "Tampilkan Riwayat Transaksi"),
    ("0", "Exit"),
]

HANDLER = {
    "1": tampil_barang,
    "2": tambah_ke_keranjang,
    "3": tampil_keranjang,
    "4": checkout,
    "5": undo_transaksi,
    "6": tampil_antrean,
    "7": tampil_harga_bst,
    "8": cari_barang,
    "9": tampil_transaksi,
}


def main():
    while True:
        print("\n" + SEP)
        print(f"{'N U S A A R T  -  S I S T E M  K A S I R':^78}")
        print(SEP)
        for nomor, label in MENU:
            print(f"  [{nomor}]  {label}")
        print(SEP)

        pilihan = input("  Pilih menu: ").strip()

        if pilihan == "0":
            print("\n  Terima kasih sudah menggunakan NusaArt. Sampai jumpa!\n")
            break
        elif pilihan in HANDLER:
            HANDLER[pilihan]()
        else:
            print("  Pilihan tidak valid, coba lagi.")


main()
