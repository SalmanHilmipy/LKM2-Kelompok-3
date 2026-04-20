class AkunBank:
  def __init__(self, nomor, pemilik, saldo_awal):
     self.nomor = nomor 
     self.pemilik = pemilik
     self.saldo = saldo_awal
     self.riwayat=[]
  
  def cek_saldo(self):
    print(f"Saldo {self.pemilik}: Rp{self.saldo}")
    
  def tarik_tunai(self, jumlah):
    if jumlah <= self.saldo and jumlah > 0:
      self.saldo -= jumlah
      self.riwayat.append(f"saldo {self.pemilik} +{jumlah}")
      print(f"{self.pemilik} menarik Rp{jumlah}")
      #print(self.riwayat)
    else:
      print("Saldo tidak cukup!")
  
  def transfer(self, tujuan, jumlah):
    if self.saldo >= jumlah and jumlah > 0:
      self.saldo -= jumlah
      tujuan.saldo += jumlah
      self.saldo -= 2500
      self.riwayat.append(f"{self.pemilik} mentransfer {jumlah}")
      print(f"Transfer Rp{jumlah} ke {tujuan.pemilik} Berhasil!")
      #print (self.riwayat)
    else:
      print("Transfer Gagal: Saldo tidak cukup.")

  def tampilkan_riwayat(self):
    print("--RIWAYAT--",(self.pemilik))
    for a in self.riwayat:
      print(self.riwayat)
            
  

