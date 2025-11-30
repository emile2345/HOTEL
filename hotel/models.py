from django.db import models
from django.utils import timezone
class Hotel(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self): return self.name
class RoomType(models.Model):
    hotel = models.ForeignKey(Hotel,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    capacity = models.PositiveSmallIntegerField(default=1)
    base_price = models.DecimalField(max_digits=10,decimal_places=2)
    def __str__(self): return f"{self.hotel.name} - {self.name}"
class Room(models.Model):
    room_number = models.CharField(max_length=20)
    room_type = models.ForeignKey(RoomType,on_delete=models.PROTECT)
    is_active = models.BooleanField(default=True)
    def __str__(self): return f"{self.room_number} ({self.room_type.name})"
class Guest(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    def __str__(self): return f"{self.first_name} {self.last_name}"
class Reservation(models.Model):
    PENDING='P'; CONFIRMED='C'; CHECKED_IN='I'; CHECKED_OUT='O'; CANCELLED='X'
    STATUS_CHOICES=[(PENDING,'Pending'),(CONFIRMED,'Confirmed'),(CHECKED_IN,'Checked in'),(CHECKED_OUT,'Checked out'),(CANCELLED,'Cancelled')]
    guest = models.ForeignKey(Guest,on_delete=models.CASCADE)
    room = models.ForeignKey(Room,on_delete=models.PROTECT,null=True,blank=True)
    room_type = models.ForeignKey(RoomType,on_delete=models.PROTECT)
    status = models.CharField(max_length=1,choices=STATUS_CHOICES,default=PENDING)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    price_total = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    def nights(self): return (self.check_out - self.check_in).days
    def __str__(self): return f"Reservation {self.id} — {self.guest}"
class Payment(models.Model):
    reservation = models.ForeignKey(Reservation,on_delete=models.CASCADE,related_name='payments')
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    paid_at = models.DateTimeField(default=timezone.now)
    method = models.CharField(max_length=50,default='cash')
    reference = models.CharField(max_length=200,blank=True)
    def __str__(self): return f"Payment {self.amount} for {self.reservation_id}"
