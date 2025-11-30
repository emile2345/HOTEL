from django.contrib import admin
from .models import Hotel,RoomType,Room,Guest,Reservation,Payment
admin.site.register(Hotel)
admin.site.register(RoomType)
admin.site.register(Room)
admin.site.register(Guest)
admin.site.register(Reservation)
admin.site.register(Payment)
