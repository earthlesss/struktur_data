import random

class NodeBST:
    def __init__(self,resi,pengirim,asal,tujuan,berat,biaya):
        self.resi = resi
        self.pengirim = pengirim
        self.asal = asal
        self.tujuan = tujuan
        self.berat = berat
        self.biaya = biaya
        self.left = None
        self.right = None
        self.height = 1

class BST:
    def __init__(self):
        self.root = None
        self.resiTerakhir = 2000

    def lis(self):
        result = []
        def lisinorder(node):
            if node:
                lisinorder(node.left)
                result.append({
                    "biaya": node.biaya,
                    "resi": node.resi
                })
                lisinorder(node.right)
        lisinorder(self.root)
        return result

    def mergeSort(self):
        lis = self.lis()
        hasil = self.merge_sort(lis)
        print("\n")
        for i in hasil:
            print(i)
        input("ketik enter untuk melanjutkan")

    def merge_sort(self,lis):
        if len(lis) <= 1:
            return lis
        mid_index = int(len(lis)/2)
        left = self.merge_sort(lis[:mid_index])
        right = self.merge_sort(lis[mid_index:])
        return self.merge(left,right)
    def merge(self,x,y):
        combine = []
        i = 0
        j = 0
        while i < len(x) and j < len(y):
            if x[i]['biaya'] < y[j]['biaya']:
                combine.append(x[i])
                i+=1
            else:
                combine.append(y[j])
                j+=1
        while i < len(x):
            combine.append(x[i])
            i+=1
        while j < len(y):
            combine.append(y[j])
            j+=1
        return combine
    
    def inorder(self):
        print("daftar resi aktif = ")
        self._inorder(self.root)
        input("ketik enter untuk melanjutkan")
    def _inorder(self,node):
        if node :
            self._inorder(node.left)
            print("\n",node.resi)
            self._inorder(node.right)
        elif self.root == None:
            print("resi belum di inputkan!!")

    def height(self, node):
        if node is None:
            return 0
        return node.height

    def get_balance(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(self.height(y.left),self.height(y.right))
        x.height = 1 + max(self.height(x.left),self.height(x.right))
        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(self.height(x.left),self.height(x.right))
        y.height = 1 + max(self.height(y.left),self.height(y.right))
        return y

    def insert(self, resi, pengirim, asal, tujuan, berat, biaya):
        self.root = self._insert(self.root, resi, pengirim, asal, tujuan, berat, biaya)

    def _insert(self, node, resi, pengirim, asal, tujuan, berat, biaya):
        if node is None:
            return NodeBST(resi, pengirim, asal, tujuan, berat, biaya)
        
        if resi < node.resi:
            node.left = self._insert(node.left, resi, pengirim, asal, tujuan, berat, biaya)
        elif resi > node.resi:
            node.right = self._insert(node.right, resi, pengirim, asal, tujuan, berat, biaya)
        else:
            return node
            
        node.height = 1 + max(self.height(node.left), self.height(node.right))
        balance = self.get_balance(node)
        
        if balance > 1 and resi < node.left.resi:
            return self.right_rotate(node)
        if balance < -1 and resi > node.right.resi:
            return self.left_rotate(node)
        if balance > 1 and resi > node.left.resi:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and resi < node.right.resi:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node

    def inputResi(self):
        while True:
            def resi():
                self.resiTerakhir += 1
                while self.contains(self.resiTerakhir):
                    self.resiTerakhir += 1
                return self.resiTerakhir
            resi = resi()
            while True:
                pengirim = input('masukan nama pengirim = ').lower().strip()
                if len(pengirim) == 0 :
                    print('input tidak boleh kosong!')
                elif not pengirim.replace(" ", "").isalpha():
                    print('input tidak boleh angka atau karakter unik!')
                else:
                    break

            while True:
                asal = input('masukan asal kota = ').lower().strip()
                tujuan = input('masukan tujuan kota = ').lower().strip()
                if len(asal) == 0 or len(tujuan) == 0 :
                    print('input tidak boleh kosong!')
                elif asal == tujuan:
                    print("kota tidak boleh sama")
                elif asal not in kota.adj_list or tujuan not in kota.adj_list:
                    print("kota tidak ada")
                elif asal not in kota.adj_list[tujuan] or tujuan not in kota.adj_list[asal]:
                    print("Rute pengiriman belum tersedia dalam jaringan")
                else:
                    jarak = kota.adj_list[asal][tujuan]
                    break
            while True:
                try:
                    berat = float(input('berat barang dengan satuan KG = '))
                    if berat <= 0:
                        print('berat harus jelas')
                    else:
                        biaya = int(round(jarak * 2000 + berat * 5000,-2))
                        break
                except ValueError:
                    print('input harus angka')
            print(f"resi = {resi}")
            print(f"pengirim = {pengirim}")
            print(f"asal = {asal}")
            print(f"tujuan = {tujuan}")
            print(f"berat = {berat} KG")
            print(f"biaya = RP.{biaya}")
            if input("konfirmasi (y/n)= ").lower() == 'y':
                self.insert(resi,pengirim,asal,tujuan,berat,biaya)
                print("Input Resi Berhasil")
                if input('ingin menambahkan lagi (y/n)').lower() == 'n':
                    break

    def contains(self, value):
        temp = self.root
        while temp is not None:
            if value < temp.resi:
                temp = temp.left
            elif value > temp.resi:
                temp = temp.right
            else:
                return True
        return False

    def find(self, value):
        temp = self.root
        while temp is not None:
            if value < temp.resi:
                temp = temp.left
            elif value > temp.resi:
                temp = temp.right
            else:
                return temp
        return False
    

resi = BST()
resi.insert(2001,"rofi",'jogja','bumklaten',5.0,29000)
resi.insert(2002,"lovi",'jogja','bumklaten',2.0,14000)
def InputResiPengirimanBaru():
    resi.inputResi()
def LihatSeluruhDataResi():
    resi.inorder()
def UrutanTransaksiResi():
    resi.mergeSort()

class Graph:
    def __init__(self):
        self.adj_list = {}

    def print_graph(self):
        print('\nkota saat ini = ')
        for vertex in self.adj_list:
            print(vertex, ':', self.adj_list[vertex])

    def add_vertex(self, vertex):
        if vertex not in self.adj_list.keys():
            self.adj_list[vertex] = {}
            return True
        return False

    def add_edge(self, v1, v2, jarak):
        if v1 in self.adj_list.keys() and v2 in self.adj_list.keys():
            self.adj_list[v1][v2] = jarak
            self.adj_list[v2][v1] = jarak
            return True
        return False

def InputHubkKota():
    kota.print_graph()
    while True:
        namakota = input('masukan nama kota (ketik 0 untuk keluar) = ').lower().strip()
        if namakota == '0' :
            break
        elif len(namakota) == 0 :
            print('input tidak boleh kosong!')
        elif not namakota.replace(" ", "").isalpha():
            print('input tidak boleh angka atau karakter unik!')
        elif namakota in kota.adj_list:
                print('kota sudah ada!')
        else:
            print(namakota)
            if input('konfirmasi (y/n) = ').lower() == 'y':
                kota.add_vertex(namakota)
                kota.print_graph()
                if input('tambah kota lagi? (y/n) = ').lower() == 'n':
                    break

def RuteAntarKota():
    kota.print_graph()
    while True:
        while True:
            kotaA = input('masukan nama kota Awal (ketik 0 untuk kembali) = ').lower().strip()
            if kotaA == '0': 
                return
            kotaB = input('masukan nama kota Tujuan (ketik 0 untuk kembali) = ').lower().strip()
            if kotaB == '0':
                return
            if kotaA == kotaB:
                print('kota tidak boleh sama')
            elif kotaA not in kota.adj_list or kotaB not in kota.adj_list:
                print('kota tidak ada cek kembali')
            elif kotaA in kota.adj_list[kotaB] or kotaB in kota.adj_list[kotaA] :
                print('rute sudah ada')
            else:
                break

        while True:
            try:
                jarak = float(input('jarak antar kota dengan satuan KM = '))
                if jarak <= 0:
                    print('jarak harus jelas')
                else:
                    break
            except ValueError:
                print('input harus angka')
        print(f"{kotaA} ke {kotaB} dengan jarak {jarak} KM")
        if input('konfirmasi penambahan (y/n) = ').lower() == 'y':
            kota.add_edge(kotaA,kotaB,jarak)
            print(f"Rute dari {kotaA} ke {kotaB} sejauh {jarak} KM berhasil ditambahkan!")
            if input("tambah rute lagi (y/n) = ").lower() == 'n':
                break


kota = Graph()
kota.add_vertex('bumklaten')
kota.add_vertex('jogja')
kota.add_vertex('solo')
kota.add_edge('bumklaten','jogja',2)
fitur1 = {
    "1": InputHubkKota,
    "2": RuteAntarKota,
}

def KelolaJaringan():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] InputHubKota")
        print("[2] RuteAntarKota")
        print("[0] Exit")
        print("="*40)
        pilihan = input(" Pilih Menu = ").strip()
        if pilihan == "0":
            print("\n Keluar Program")
            break
        elif pilihan in fitur1:
            fitur1[pilihan]()
        else:
            print("pilihan tidak valid!!")

fitur2 = {
    "1": InputResiPengirimanBaru,
    "2": LihatSeluruhDataResi,
    "3": UrutanTransaksiResi,
}

def KelolaAdministrasiResiPengiriman():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] Input Resi Pengiriman Baru")
        print("[2] Lihat Seluruh Data Resi")
        print("[3] Urutan Biaya Transaksi")
        print("[0] Exit")
        print("="*40)
        pilihan = input(" Pilih Menu = ").strip()
        if pilihan == "0":
            print("\n Keluar Program")
            break
        elif pilihan in fitur2:
            fitur2[pilihan]()
        else:
            print("pilihan tidak valid!!")

datakurir = []
manifest = {}  

def InputDataKurir():
    while True:
        while True:
            idkurir = input('masukan ID Kurir = ').strip()
            if len(idkurir) == 0:
                print('input tidak boleh kosong!')
            elif any(k['id'] == idkurir for k in datakurir):
                print('ID Kurir sudah ada!')
            else:
                break

        while True:
            namakurir = input('masukan Nama Kurir = ').lower().strip()
            if len(namakurir) == 0:
                print('input tidak boleh kosong!')
            elif not namakurir.replace(" ", "").isalpha():
                print('input tidak boleh angka atau karakter unik!')
            else:
                break

        while True:
            print('pilih Jenis Kendaraan:')
            print('  [1] Motor')
            print('  [2] Mobil')
            print('  [3] Truck')
            pilihanKendaraan = input('pilihan = ').strip()
            if pilihanKendaraan == '1':
                kendaraan = 'Motor'
                break
            elif pilihanKendaraan == '2':
                kendaraan = 'Mobil'
                break
            elif pilihanKendaraan == '3':
                kendaraan = 'Truck'
                break
            else:
                print('pilihan tidak valid!')

        datakurir.append({
            'id': idkurir,
            'nama': namakurir,
            'kendaraan': kendaraan
        })
        print('Data Kurir Berhasil Diinputkan')

        if input('Apakah ingin menambahkan data Kurir lagi (Y/N)? = ').upper() != 'Y':
            break

def _tampilSemuaKurir():
    print('\ndaftar kurir terdaftar = ')
    print("-"*40)
    for k in datakurir:
        print(f"  ID: {k['id']}  |  Nama: {k['nama']}  |  Kendaraan: {k['kendaraan']}")
    print("-"*40)

def _tampilSemuaResi():
    print('\ndaftar resi tersedia = ')
    print("-"*40)
    semuaresi = resi.lis()
    if len(semuaresi) == 0:
        print('  belum ada resi di sistem!')
    else:
        # kumpulkan resi yang sudah diplot ke kurir manapun
        resisudahdiplot = []
        for lisresi in manifest.values():
            resisudahdiplot.extend(lisresi)
        for r in semuaresi:
            status = '(sudah diplot)' if r['resi'] in resisudahdiplot else ''
            print(f"  No. Resi: {r['resi']}  {status}")
    print("-"*40)

def PlottingPenugasanManifest():
    if len(datakurir) == 0:
        print('belum ada data kurir! silahkan input kurir terlebih dahulu.')
        input('ketik enter untuk melanjutkan')
        return

    semuaresi = resi.lis()
    if len(semuaresi) == 0:
        print('belum ada data resi di sistem!')
        input('ketik enter untuk melanjutkan')
        return

    # tampil semua kurir lalu pilih
    _tampilSemuaKurir()
    while True:
        idkurir = input('masukan ID Kurir yang akan ditugaskan = ').strip()
        kurirpilihan = None
        for k in datakurir:
            if k['id'] == idkurir:
                kurirpilihan = k
                break
        if kurirpilihan is None:
            print('ID Kurir tidak ditemukan!')
        else:
            break

    if idkurir not in manifest:
        manifest[idkurir] = []

    resisudahdiplot = []
    for kid, lisresi in manifest.items():
        if kid != idkurir:
            resisudahdiplot.extend(lisresi)

    print(f"\nmenambahkan resi untuk kurir: {kurirpilihan['nama']} ({kurirpilihan['kendaraan']})")

    while True:
        _tampilSemuaResi()
        noresi = input('masukan No. Resi (ketik 0 untuk selesai) = ').strip()

        if noresi == '0':
            break

        try:
            noresiint = int(noresi)
        except ValueError:
            print('No. Resi harus berupa angka!')
            continue

        if not resi.contains(noresiint):
            print('No. Resi tidak ditemukan di sistem!')
        elif noresiint in resisudahdiplot:
            print('Resi ini sudah diplot ke kurir lain!')
        elif noresiint in manifest[idkurir]:
            print('Resi ini sudah ada di manifest kurir ini!')
        else:
            manifest[idkurir].append(noresiint)
            print(f'Resi {noresiint} berhasil ditambahkan ke manifest kurir {kurirpilihan["nama"]}!')

    print(f'\nPlotting selesai. Total resi untuk {kurirpilihan["nama"]}: {len(manifest[idkurir])} paket')
    input('ketik enter untuk melanjutkan')

def _hitungLencanaBonus(jumlahpaket):
    if jumlahpaket == 0:
        return 'Kurir Santai', 0
    elif 1 <= jumlahpaket <= 3:
        return 'Kurir Reguler', 25000
    elif 4 <= jumlahpaket <= 6:
        return 'Kurir Produktif', 60000
    else:
        return 'Kurir Elite', 120000

def TampilManifestBonusInsentif():
    if len(datakurir) == 0:
        print('belum ada data kurir!')
        input('ketik enter untuk melanjutkan')
        return

    print('\n')
    print("="*50)
    print(" "*10, "Manifest & Bonus Insentif Kurir")
    print("="*50)

    for k in datakurir:
        idkurir = k['id']
        lisresi = manifest.get(idkurir, [])
        jumlahpaket = len(lisresi)
        lencana, bonus = _hitungLencanaBonus(jumlahpaket)

        print(f"\nID Kurir    : {k['id']}")
        print(f"Nama Kurir  : {k['nama']}")
        print(f"Kendaraan   : {k['kendaraan']}")
        print(f"Lencana     : {lencana}")
        print(f"Bonus       : Rp {bonus:,}".replace(',', '.'))
        print(f"Total Paket : {jumlahpaket} paket")
        print("  Daftar Resi yang Dibawa:")

        if jumlahpaket == 0:
            print("    (belum ada resi yang diassign)")
        else:
            for noresi in lisresi:
                node = resi.find(noresi)
                if node:
                    print(f"    - Resi {node.resi} | {node.pengirim} | {node.asal} -> {node.tujuan} | {node.berat} KG | Rp {node.biaya:,}".replace(',','.'))
        print("-"*50)

    input('ketik enter untuk melanjutkan')

fitur3 = {
    "1": InputDataKurir,
    "2": PlottingPenugasanManifest,
    "3": TampilManifestBonusInsentif,
}

def KelolaKurirManifest():
    while True:
        print('\n')
        print("="*40)
        print(" "*4, "Kelola Kurir & Manifest Pengantaran")
        print("="*40)
        print("[1] Input Data Kurir")
        print("[2] Plotting Penugasan Manifest")
        print("[3] Tampil Manifest & Aturan Bonus Insentif")
        print("[0] Kembali ke Menu Utama")
        print("="*40)
        pilihan = input(" Pilih Menu = ").strip()
        if pilihan == "0":
            break
        elif pilihan in fitur3:
            fitur3[pilihan]()
        else:
            print("pilihan tidak valid!!")

fitur = {
    "1": KelolaJaringan,
    "2": KelolaAdministrasiResiPengiriman,
    "3": KelolaKurirManifest,
}

def mainMenu():
    while True:
        print('\n')
        print("="*40)
        print(" "*10,"Main Menu")
        print("="*40)
        print("[1] Kelola Jaringan")
        print("[2] Kelola Administrasi Resi Pengiriman")
        print("[3] Kelola Kurir dan Manifest Pengantaran")
        print("[0] Exit")
        print("="*40)
        pilihan = input(" Pilih Menu = ").strip()
        if pilihan == "0":
            print("\n Keluar Program")
            break
        elif pilihan in fitur:
            fitur[pilihan]()
        else:
            print("pilihan tidak valid!!")

mainMenu()