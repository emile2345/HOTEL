from django.shortcuts import render, get_object_or_404, redirect
from .models import RoomType,Guest,Reservation
from .forms import ReservationForm
from django.contrib import messages
def room_list(request):
    types = RoomType.objects.select_related('hotel').all()
    return render(request,'hotel/room_list.html',{'types':types})
def create_reservation(request,type_id):
    rt = get_object_or_404(RoomType,pk=type_id)
    if request.method=='POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            gd = form.cleaned_data
            guest, _ = Guest.objects.get_or_create(first_name=gd['first_name'], last_name=gd['last_name'],
                                                   defaults={'email':gd.get('email',''),'phone':gd.get('phone','')})
            res = Reservation.objects.create(guest=guest,room_type=rt,check_in=gd['check_in'],check_out=gd['check_out'],
                                             price_total=rt.base_price * ((gd['check_out'] - gd['check_in']).days))
            messages.success(request,'Reservation created, pending confirmation.')
            return redirect('hotel:booking_confirm', pk=res.pk)
    else:
        form = ReservationForm()
    return render(request,'hotel/create_reservation.html',{'form':form,'room_type':rt})
def booking_confirm(request,pk):
    res = get_object_or_404(Reservation,pk=pk)
    return render(request,'hotel/booking_confirm.html',{'reservation':res})

