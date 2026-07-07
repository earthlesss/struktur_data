class NodeBST:
    def __init__(self,aid,nama,awal,rujukan,hari,biaya):
        self.aid = aid
        self.nama = nama
        self.awal = awal
        self.rujukan = rujukan
        self.hari = hari
        self.biaya = biaya
        self.left = None
        self.right = None
        self.height = 1

class BST:
    def __init__(self):
        self.root = None
        self.antrianTerakhir = 2000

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

    def insert(self, aid,nama,awal,rujukan,hari,biaya):
        self.root = self._insert(self.root, aid, nama, awal, rujukan, hari, biaya)

    def _insert(self,aid,nama,awal,rujukan,hari,biaya):
        if node is None:
            return NodeBST(aid,nama,awal,rujukan,hari,biaya)
        
        if aid < node.aid:
            node.left = self._insert(node.left, aid, nama, awal, rujukan, hari, biaya)
        elif aid > node.aid:
            node.right = self._insert(node.right, aid, nama, awal, rujukan, hari, biaya)
        else:
            return node
            
        node.height = 1 + max(self.height(node.left), self.height(node.right))
        balance = self.get_balance(node)
        
        if balance > 1 and aid < node.left.aid:
            return self.right_rotate(node)
        if balance < -1 and aid > node.right.aid:
            return self.left_rotate(node)
        if balance > 1 and aid > node.left.aid:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and aid < node.right.aid:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node

    def inputResi(self):
        while True:
            def resi():
                self.antrianTerakhirTerakhir += 1
                while self.contains(self.antrianTerakhir):
                    self.antrianTerakhir += 1
                return self.antrianTerakhir
            resi = resi()
            while True:
                nama = input('masukan nama nama = ').lower().strip()
                if len(nama) == 0 :
                    print('input tidak boleh kosong!')
                elif not nama.replace(" ", "").isalpha():
                    print('input tidak boleh angka atau karakter unik!')
                else:
                    break

            while True:
                awal = input('masukan awal RS = ').lower().strip()
                rujukan = input('masukan rujukan RS = ').lower().strip()
                if len(awal) == 0 or len(rujukan) == 0 :
                    print('input tidak boleh kosong!')
                elif awal == rujukan:
                    print("kota tidak boleh sama")
                elif awal not in kota.adj_list or rujukan not in kota.adj_list:
                    print("kota tidak ada")
                elif awal not in kota.adj_list[rujukan] or rujukan not in kota.adj_list[awal]:
                    print("Rute nama belum tersedia dalam jaringan")
                else:
                    jarak = kota.adj_list[awal][rujukan]
                    break
            while True:
                try:
                    hari = float(input('hari barang dengan satuan KG = '))
                    if hari <= 0:
                        print('hari harus jelas')
                    else:
                        biaya = int(round(jarak * 10000 + hari * 500000,-2))
                        break
                except ValueError:
                    print('input harus angka')
            print(f"resi = {resi}")
            print(f"nama = {nama}")
            print(f"awal = {awal}")
            print(f"rujukan = {rujukan}")
            print(f"hari = {hari} KG")
            print(f"biaya = RP.{biaya}")
            if input("konfirmasi (y/n)= ").lower() == 'y':
                self.insert(resi,nama,awal,rujukan,hari,biaya)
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

def RegistrasiPasienRawatInap():
    pasien = BST()
    pasien.insert(2001,"rofi",'tegal','cakre',5.0,29000)
    pasien.insert(2002,"lovi",'cakre','tegal',2.0,14000)

def LihatseluruhPasienTerdaftar():
    pass
def UrutanPasienBerdasarkanBiayaTerbesar():
    pass
def UndoregistrasiTerakhit():
    pass

fitur2 = {
    "1": RegistrasiPasienRawatInap,
    "2": LihatseluruhPasienTerdaftar,
    "3": UrutanPasienBerdasarkanBiayaTerbesar,
    "4": UndoregistrasiTerakhit,
}
def KelolaAdministrasiPasienRawatInap():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] Input Faskes Baru")
        print("[2] Input Jalur Ambulans")
        print("[3] Tambah Antrean Farmasi")
        print("[4] Panggil Antrean Farmasi")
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


class Graph:
    def __init__(self):
        self.adj_list = {}

    def print_graph(self):
        print('\nRumah Sakit saat ini = ')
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
    
    def InputRumahSakit(self):
        self.print_graph()
        while True:
            RumahSakit = input('masukan nama RS (ketik 0 untuk keluar) = ').lower().strip().replace(" ", "")
            if RumahSakit == '0' :
                break
            elif len(RumahSakit) == 0 :
                print('input tidak boleh kosong!')
            elif RumahSakit in self.adj_list:
                    print('RS sudah ada!')
            else:
                print(RumahSakit)
                if input('konfirmasi (y/n) = ').lower() == 'y':
                    self.add_vertex(RumahSakit)
                    self.print_graph()
                    if input('tambah RS lagi? (y/n) = ').lower() == 'n':
                        break

    def JalurAmbulans(self):
        self.print_graph()
        while True:
            if len(self.adj_list) == 0:
                print("RS belum di inputkan")
                break
            while True:
                RumahsakitA = input('masukan nama RS Awal (ketik 0 untuk kembali) = ').lower().strip()
                if RumahsakitA == '0': 
                    return
                RumahsakitB = input('masukan nama RS rujukan (ketik 0 untuk kembali) = ').lower().strip()
                if RumahsakitB == '0':
                    return
                if RumahsakitA == RumahsakitB:
                    print('RS tidak boleh sama')
                elif RumahsakitA not in self.adj_list or RumahsakitB not in self.adj_list:
                    print('RS tidak ada cek kembali')
                elif RumahsakitA in self.adj_list[RumahsakitB] or RumahsakitB in self.adj_list[RumahsakitA] :
                    print('rute sudah ada')
                else:
                    break
            while True:
                try:
                    jarak = float(input('jarak antar RS dengan satuan Menit = '))
                    if jarak <= 0:
                        print('jarak harus jelas')
                    else:
                        break
                except ValueError:
                    print('input harus angka')
            print(f"{RumahsakitA} ke {RumahsakitB} dengan jarak {jarak}/menit")
            if input('konfirmasi penambahan (y/n) = ').lower() == 'y':
                kota.add_edge(RumahsakitA,RumahsakitB,jarak)
                print(f"Rute dari {RumahsakitA} ke {RumahsakitB} sejauh {jarak} KM berhasil ditambahkan!")
                if input("tambah rute lagi (y/n) = ").lower() == 'n':
                    break

class Node:
    def __init__(self, value):
        self.value = []
        self.next = None

class Queue:
    def __init__(self, value):
        self.antrean = [value]
        self.first = self.antrean[0]
        self.last = self.antrean[-1]
        self.length = len(self.antrean)

    def print_queue(self):
        temp = self.antrean
        print(temp)

    def enqueue(self):
        temp = self.antrean
        while True:
            pasien = input('masukan ID pasien (ketik 0 untuk keluar) = ').lower().strip().replace(" ", "")
            if pasien == '0' :
                break
            elif int(pasien) < 0 :
                print("input yang benar!!")
            elif len(pasien) == 0 :
                print('input tidak boleh kosong!')
            elif pasien in temp:
                    print('ID sudah ada!')
            else:
                print(pasien)
                if input('konfirmasi (y/n) = ').lower() == 'y':
                    temp.append(pasien)
                    self.print_queue()
                    if input('tambah ID lagi? (y/n) = ').lower() == 'n':
                        break

    def dequeue(self):
        temp = self.antrean
        after = temp.pop(0)
        print(after, "pelayanan selesai")
        print("sisa antrean", temp)
        input("klik apa saja untuk melanjutkan")



def InputFaskesBaru():
    rs.add_vertex("tegal")
    rs.add_vertex("cakre")
    rs.InputRumahSakit()
def InputJalurAmbulans():
    rs.JalurAmbulans()
def TambahAntreanFarmasi():
    antre.enqueue()
def PanggilAntreanFarmasi():
    antre.dequeue()

fitur1 = {
    "1": InputFaskesBaru,
    "2": InputJalurAmbulans,
    "3": TambahAntreanFarmasi,
    "4": PanggilAntreanFarmasi,
}

def KelolaJaringanAmbulanDanAntreanFarmasi():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] Input Faskes Baru")
        print("[2] Input Jalur Ambulans")
        print("[3] Tambah Antrean Farmasi")
        print("[4] Panggil Antrean Farmasi")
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


fitur = {
    "1": KelolaJaringanAmbulanDanAntreanFarmasi,
    "2": KelolaAdministrasiPasienRawatInap,
}

def mainMenu():
    while True:
        print('\n')
        print("="*40)
        print(" "*10,"Main Menu")
        print("="*40)
        print("[1] Kelola Jaringan Ambulan Dan Antrean Farmasi")
        print("[2] Kelola Administrasi Pasien Rawat Inap(belom jadi)")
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


pasien = BST()
antre = Queue(1)
rs= Graph() 
mainMenu()
