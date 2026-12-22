from django.db import models
from django.contrib.auth.models import User
from events.models import Event


class Booking(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    number_of_tickets = models.PositiveIntegerField(default=1)
    booking_date = models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=20,default='Confirmed')
    def __str__(self):
        return self.customer.username