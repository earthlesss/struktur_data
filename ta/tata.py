import random

class NodeBST:
    def __init__(self,resi,user,asal,tujuan,berat,biaya):
        self.resi = resi
        self.user = user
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

    def prinMerge(self):
            lis = self.mergeSort() 
            print("daftar diurutkan berdasarkan Biaya Tertinggi = ")
            print('='*110)
            print(f"| biaya{'':<4} | no resi{'':<4}| customer{'':<13}| asal{'':<16} | tujuan{'':<15}| berat{'':<5} |")
            print('='*110)
            for i in range(len(lis)):
                print(f"| RP.{lis[i][5]:<6} | {lis[i][0]:<10} | {lis[i][1]:<20} | {lis[i][2]:<20} | {lis[i][3]:<20} | {lis[i][4]:<8}KG | ")
            input("klik apapun untuk lanjut")

    def mergeSort(self):
        data = self.DFS_inorder()
        hasil = self.merge_sort(data)
        return hasil

    def merge_sort(self, lis):
        if len(lis) <= 1:
            return lis
        mid_index = int(len(lis)/2)
        left = self.merge_sort(lis[:mid_index])
        right = self.merge_sort(lis[mid_index:])
        return self.merge(left, right)

    def merge(self, x, y):
        combine = []
        i = 0
        j = 0
        while i < len(x) and j < len(y):
            if x[i][5] > y[j][5]:
                combine.append(x[i])
                i += 1
            else:
                combine.append(y[j])
                j += 1
        while i < len(x):
            combine.append(x[i])
            i += 1
        while j < len(y):
            combine.append(y[j])
            j += 1
        return combine
    
    def prininorder(self):
        lis = self.DFS_inorder()
        print("daftar resi aktif = ")
        print('='*110)
        print(f"| no resi{'':<4}| customer{'':<13}| asal{'':<16} | tujuan{'':<15}| jarak{'':<5} | biaya    |")
        print('='*110)
        for i in range(len(lis)):
            print(f"| {lis[i][0]:<10} | {lis[i][1]:<20} | {lis[i][2]:<20} | {lis[i][3]:<20} | {lis[i][4]:<8}KM | RP.{lis[i][5]} | ")
        input("klik apapun untuk lanjut")
    
    def DFS_inorder(self):
        result = []
        def tranverse(current_node):
            if current_node.left is not None:
                tranverse(current_node.left)
            result.append([current_node.resi,current_node.user,current_node.asal,current_node.tujuan,current_node.berat,current_node.biaya])
            if current_node.right is not None:
                tranverse(current_node.right)
        tranverse(self.root)
        return result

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

    def insert(self, resi, user, asal, tujuan, berat, biaya):
        self.root = self._insert(self.root, resi, user, asal, tujuan, berat, biaya)

    def _insert(self, node, resi, user, asal, tujuan, berat, biaya):
        if node is None:
            return NodeBST(resi, user, asal, tujuan, berat, biaya)
        
        if resi < node.resi:
            node.left = self._insert(node.left, resi, user, asal, tujuan, berat, biaya)
        elif resi > node.resi:
            node.right = self._insert(node.right, resi, user, asal, tujuan, berat, biaya)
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
                user = input('masukan nama user = ').lower().strip()
                if len(user) == 0 :
                    print('input tidak boleh kosong!')
                elif not user.replace(" ", "").isalpha():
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
                    print("Rute useran belum tersedia dalam jaringan")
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
            print(f"user = {user}")
            print(f"asal = {asal}")
            print(f"tujuan = {tujuan}")
            print(f"berat = {berat} KG")
            print(f"biaya = RP.{biaya}")
            if input("konfirmasi (y/n)= ").lower() == 'y':
                self.insert(resi,user,asal,tujuan,berat,biaya)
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
resi.insert(2002,"lovi",'bumklaten','jogja',2.0,44000)
resi.insert(2003,"bumi",'solo','bumklaten',2.0,34000)
resi.insert(2004,"yoga",'solo','jogja',4.0,28000)
def InputResiuseranBaru():
    resi.inputResi()
def LihatSeluruhDataResi():
    resi.prininorder()
def UrutanTransaksiResi():
    resi.prinMerge()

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
kota.add_vertex('sleman')
kota.add_edge('bumklaten','jogja',2.0)
kota.add_edge('bumklaten','solo',2.0)
kota.add_edge('solo','jogja',4.0)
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
    "1": InputResiuseranBaru,
    "2": LihatSeluruhDataResi,
    "3": UrutanTransaksiResi,
}

def KelolaAdministrasiResiuseran():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] Input Resi useran Baru")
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


daftarKurir = []
manifestKurir = {}
idKurirTerakhir = 0

def inputKurir(nama, kendaraan):
    global idKurirTerakhir
    idKurirTerakhir += 1
    idKurir = f"BUM{idKurirTerakhir:03d}"
    daftarKurir.append({"id": idKurir, "nama": nama, "kendaraan": kendaraan})
    manifestKurir[idKurir] = []

inputKurir("bumi", "motor")
inputKurir("yoga", "mobil")
inputKurir("santoso", "truck")
manifestKurir["BUM001"].append(2001)
manifestKurir["BUM001"].append(2003)
manifestKurir["BUM002"].append(2002)

def tampilDaftarKurir():
    print('\ndaftar kurir = ')
    print('='*55)
    print(f"| id kurir{'':<3} | nama kurir{'':<10} | kendaraan{'':<6} |")
    print('='*55)
    for k in daftarKurir:
        print(f"| {k['id']:<10} | {k['nama']:<20} | {k['kendaraan']:<15} |")
    print('='*55)

def InputDataKurir():
    global idKurirTerakhir
    while True:
        idKurirTerakhir += 1
        idKurir = f"BUM{idKurirTerakhir:03d}"
        print(f"ID Kurir otomatis = {idKurir}")
        while True:
            namaKurir = input('masukan nama kurir = ').lower().strip()
            if len(namaKurir) == 0:
                print('input tidak boleh kosong!')
            elif not namaKurir.replace(" ", "").isalpha():
                print('input tidak boleh angka atau karakter unik!')
            elif any(k['nama'] == namaKurir for k in daftarKurir):
                print(f"kurir dengan nama '{namaKurir}' sudah terdaftar!")
            else:
                break
        while True:
            print('jenis kendaraan: 1) Motor  2) Mobil  3) Truck')
            pilihKendaraan = input('pilih jenis kendaraan (1/2/3) = ').strip()
            if pilihKendaraan == '1':
                kendaraan = 'motor'
                break
            elif pilihKendaraan == '2':
                kendaraan = 'mobil'
                break
            elif pilihKendaraan == '3':
                kendaraan = 'truck'
                break
            else:
                print('pilihan tidak valid!')
        daftarKurir.append({"id": idKurir, "nama": namaKurir, "kendaraan": kendaraan})
        manifestKurir[idKurir] = []
        print(f"Data Kurir Berhasil Diinputkan")
        if input('ingin menambahkan lagi (y/n)? ').lower() == 'n':
            break

def PlottingPenugasanManifest():
    if len(daftarKurir) == 0:
        print('belum ada data kurir!')
        return
    tampilDaftarKurir()

    while True:
        idPilih = input('masukan ID Kurir yang akan ditugaskan (0 untuk batal) = ').upper().strip()
        if idPilih == '0':
            return
        if not any(k['id'] == idPilih for k in daftarKurir):
            print('ID kurir tidak ditemukan!')
        else:
            break
    if resi.root is None:
        print('belum ada data resi!')
        return
    resi.prininorder()

    while True:
        try:
            noResi = int(input('masukan No. Resi yang akan diserahkan ke kurir (0 untuk selesai) = '))
        except ValueError:
            print('input harus angka!')
            continue
        if noResi == 0:
            break
        if not resi.contains(noResi):
            print('no resi tidak ditemukan!')
        elif noResi in manifestKurir[idPilih]:
            print('resi sudah ada dalam manifest kurir ini!')
        else:
            sudahDiKurir = None
            for idK, listR in manifestKurir.items():
                if noResi in listR and idK != idPilih:
                    sudahDiKurir = idK
                    break
            if sudahDiKurir:
                print(f"resi {noResi} sudah diassign ke kurir {sudahDiKurir}!")
            else:
                manifestKurir[idPilih].append(noResi)
                print(f"resi {noResi} berhasil ditambahkan ke kurir {idPilih}")

    print("Plotting Manifest Selesai")
    input('klik apapun untuk lanjut')

def TampilManifestDanBonus():
    if len(daftarKurir) == 0:
        print('belum ada data kurir!')
        input('klik apapun untuk lanjut')
        return
    for k in daftarKurir:
        idK = k['id']
        listResi = manifestKurir[idK]
        jumlahPaket = len(listResi)

        if jumlahPaket == 0:
            lencana = 'Kurir Santai'
            bonus = 0
        elif jumlahPaket <= 3:
            lencana = 'Kurir Reguler'
            bonus = 25000
        elif jumlahPaket <= 6:
            lencana = 'Kurir Produktif'
            bonus = 60000
        else:
            lencana = 'Kurir Elite'
            bonus = 120000

        print('\n' + '='*70)
        print(f"  ID Kurir   : {idK}")
        print(f"  Nama       : {k['nama']}")
        print(f"  Kendaraan  : {k['kendaraan']}")
        print(f"  Lencana    : {lencana}")
        print(f"  Komisi Bonus Insentif : RP.{bonus}")
        print('-'*70)
        if jumlahPaket == 0:
            print('  (tidak ada paket)')
        else:
            print(f"  {'no resi':<12} | {'customer':<20} | {'asal':<15} | {'tujuan':<15} | {'biaya':<10}")
            print('  ' + '-'*68)
            for noResi in listResi:
                node = resi.find(noResi)
                if node:
                    print(f"  {node.resi:<12} | {node.user:<20} | {node.asal:<15} | {node.tujuan:<15} | RP.{node.biaya}")
        print('='*70)
    input('\nklik apapun untuk lanjut')

fitur3 = {
    "1": InputDataKurir,
    "2": PlottingPenugasanManifest,
    "3": TampilManifestDanBonus,
}

def KelolaKurirManifest():
    while True:
        print('\n')
        print("="*40)
        print(" "*4,"Kelola Kurir dan Manifest")
        print("="*40)
        print("[1] Input Data Kurir")
        print("[2] Plotting Penugasan Manifest")
        print("[3] Tampil Manifest & Aturan Bonus Insentif")
        print("[0] Kembali ke Menu Utama")
        print("="*40)
        pilihan = input(" Pilih Menu = ").strip()
        if pilihan == "0":
            print("\n Kembali ke Menu Utama")
            break
        elif pilihan in fitur3:
            fitur3[pilihan]()
        else:
            print("pilihan tidak valid!!")


fitur = {
    "1": KelolaJaringan,
    "2": KelolaAdministrasiResiuseran,
    "3": KelolaKurirManifest,
}

def mainMenu():
    while True:
        print('\n')
        print("="*40)
        print(" "*10,"Silog Main Menu")
        print("="*40)
        print("[1] Kelola Jaringan")
        print("[2] Kelola Administrasi Resi useran")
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