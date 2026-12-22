from django.db import models
from django.contrib.auth.models import User


class Event(models.Model):

    CATEGORY_CHOICES = [
        ('Food Festival', 'Food Festival'),
        ('Birthday', 'Birthday'),
        ('Sports', 'Sports'),
        ('Concert', 'Concert'),
        ('Other', 'Other'),
    ]

    organizer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    venue = models.CharField(max_length=200)
    event_date = models.DateField()
    event_time = models.TimeField()
    ticket_price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.PositiveIntegerField()

    image = models.ImageField(
        upload_to='images/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title