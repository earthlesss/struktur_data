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
            if temp == '0' :
                break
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
        print("antrean berikutnya",temp[0])
        print("sisa antrean", temp)
        break

my_queue = Queue(1)
my_queue.enqueue()
my_queue.print_queue()
my_queue.dequeue()
