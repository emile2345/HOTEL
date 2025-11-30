from rest_framework import serializers
from .models import RoomType,Room,Guest,Reservation,Payment
class RoomTypeSerializer(serializers.ModelSerializer):
    class Meta: model = RoomType; fields='__all__'
class RoomSerializer(serializers.ModelSerializer):
    class Meta: model = Room; fields='__all__'
class GuestSerializer(serializers.ModelSerializer):
    class Meta: model = Guest; fields='__all__'
class ReservationSerializer(serializers.ModelSerializer):
    class Meta: model = Reservation; fields='__all__'
class PaymentSerializer(serializers.ModelSerializer):
    class Meta: model = Payment; fields='__all__'
