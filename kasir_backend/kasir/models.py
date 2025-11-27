
from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class Kasir(models.Model):
    nama=models.CharField(max_length=100)
    username=models.CharField(max_length=50, unique=True)
    password=models.CharField(max_length=200)
    role=models.CharField(max_length=20, default='kasir')

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)

class Barang(models.Model):
    nama=models.CharField(max_length=100)
    harga=models.IntegerField()

class Transaksi(models.Model):
    tanggal=models.DateTimeField(auto_now_add=True)
    total=models.IntegerField()

class ItemTransaksi(models.Model):
    transaksi=models.ForeignKey(Transaksi,on_delete=models.CASCADE,related_name='items')
    barang=models.ForeignKey(Barang,on_delete=models.CASCADE)
    qty=models.IntegerField()
