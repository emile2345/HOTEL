from django.urls import path
from . import views
app_name='hotel'
urlpatterns=[
    path('',views.room_list,name='room_list'),
    path('book/<int:type_id>/',views.create_reservation,name='create_reservation'),
    path('booking/<int:pk>/',views.booking_confirm,name='booking_confirm'),
]
