
from django.urls import path
from .views import login_api, barang_api, transaksi_api, riwayat_api

urlpatterns=[
 path('login/',login_api),
 path('barang/',barang_api),
 path('transaksi/',transaksi_api),
 path('riwayat/',riwayat_api),
]
