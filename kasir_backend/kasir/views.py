
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Kasir, Barang, Transaksi, ItemTransaksi
from .serializers import KasirSerializer, BarangSerializer, TransaksiSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username=request.data.get('username')
    password=request.data.get('password')
    try:
        user=Kasir.objects.get(username=username)
        if not user.check_password(password):
            return Response({'error':'Password salah'}, status=400)
    except Kasir.DoesNotExist:
        return Response({'error':'User tidak ditemukan'}, status=404)
    refresh=RefreshToken.for_user(user)
    return Response({
        'access':str(refresh.access_token),
        'refresh':str(refresh),
        'user':KasirSerializer(user).data
    })

@api_view(['GET','POST'])
def barang_api(request):
    if request.method=='GET':
        return Response(BarangSerializer(Barang.objects.all(),many=True).data)
    s=BarangSerializer(data=request.data)
    if s.is_valid(): s.save(); return Response(s.data)
    return Response(s.errors)

@api_view(['POST'])
def transaksi_api(request):
    items=request.data.get('items',[])
    total=sum([i['qty']*i['harga'] for i in items])
    trans=Transaksi.objects.create(total=total)
    for i in items:
        ItemTransaksi.objects.create(
            transaksi=trans,
            barang_id=i['barang_id'],
            qty=i['qty']
        )
    return Response({'status':'ok','total':total})

@api_view(['GET'])
def riwayat_api(request):
    return Response(TransaksiSerializer(Transaksi.objects.all(),many=True).data)
