from django.urls import path
from rest_framework import routers, viewsets
from .serializers import RoomTypeSerializer,RoomSerializer,GuestSerializer,ReservationSerializer,PaymentSerializer
from .models import RoomType,Room,Guest,Reservation,Payment
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
class SimpleViewSet(viewsets.ModelViewSet):
    pass
class RoomTypeViewSet(viewsets.ModelViewSet):
    queryset = RoomType.objects.all(); serializer_class = RoomTypeSerializer
class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all(); serializer_class = RoomSerializer
class GuestViewSet(viewsets.ModelViewSet):
    queryset = Guest.objects.all(); serializer_class = GuestSerializer
class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all(); serializer_class = ReservationSerializer
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all(); serializer_class = PaymentSerializer
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register('roomtypes',RoomTypeViewSet)
router.register('rooms',RoomViewSet)
router.register('guests',GuestViewSet)
router.register('reservations',ReservationViewSet)
router.register('payments',PaymentViewSet)
urlpatterns = router.urls
