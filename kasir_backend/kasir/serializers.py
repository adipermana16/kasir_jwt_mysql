
from rest_framework import serializers
from .models import Barang, Kasir, Transaksi, ItemTransaksi

class KasirSerializer(serializers.ModelSerializer):
    class Meta:
        model=Kasir
        fields=['id','nama','username','role']

class BarangSerializer(serializers.ModelSerializer):
    class Meta: model=Barang; fields='__all__'

class ItemTransaksiSerializer(serializers.ModelSerializer):
    class Meta: model=ItemTransaksi; fields='__all__'

class TransaksiSerializer(serializers.ModelSerializer):
    items=ItemTransaksiSerializer(many=True)
    class Meta: model=Transaksi; fields='__all__'
