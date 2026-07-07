import random

class Node:
    def __init__(self,resi,pengirim,asal,tujuan,berat,biaya):
        self.resi = None
        self.pengirim = None
        self.asal = None
        self.tujuan = None
        self.berat = None
        self.biaya = None
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def preorder(self):
        self._preorder(self.root)

    def _preorder(self, node):
        if node is None:
            return
        print(node.value)
        self._preorder(node.left)
        self._preorder(node.right)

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
    
    def insert(self, resi,pengirim,asal,tujuan,berat,biaya):
        new_node = Node(resi,pengirim,asal,tujuan,berat,biaya)
        if self.root is None:
            self.root = new_node
            return True
        temp = self.root
        while True:
            if new_node.resi == temp.resi:
                return False
            if new_node.resi < temp.resi:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def inputResi(self):
        def resi_acak():
            resi = str(random.randint(100,999))
            resi = "2"+ resi
            print('resi = ',resi)
            if self.contains(resi) == False :
                return int(resi)
            else:
                resi_acak()
        resi = resi_acak()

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
            if len(asal) or len(tujuan) == 0 :
                print('input tidak boleh kosong!')
            elif asal or tujuan not in kota.adj_list:
                print("kota tidak ada")
            else:
                jarak = kota[asal][tujuan]
                break
        while True:
            try:
                berat = float(input('berat barang dengan satuan KG = '))
                if berat <= 0:
                    print('jarak harus jelas')
                else:
                    break
            except ValueError:
                print('input harus angka')
            biaya = int(round(jarak * 2000 + berat * 5000,-2))
        self.insert(resi,pengirim,asal,tujuan,berat,biaya)


def InputResiPengirimanBaru():
    resie.inputResi()
def LihatSeluruhDataResi():
    print('belom')
def UrutanTransaksiResi():
    print('belom')


resie = BST()
kota = Graph()
kota.add_vertex('bumklaten')
fitur2 = {
    "1": InputResiPengirimanBaru,
    "2": LihatSeluruhDataResi,
    "3": UrutanTransaksiResi,
}

def mainMenuDua():
    while True:
        print('\n')
        print("="*40)
        print(" "*6,"Kelolah Jaringan Hub")
        print("="*40)
        print("[1] Input Resi Pengiriman Baru")
        print("[2] Lihat Seluruh Data Resi")
        print("[3] UrutanTransaksiResi")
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


mainMenuDua()