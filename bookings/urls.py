from django.urls import path
from . import views

urlpatterns = [
    path('book/<int:id>/', views.book_event, name='book_event'),
    path('my_bookings/',views.my_bookings,name='my_bookings'),
    path('cancel/<int:id>/',views.cancel_booking,name='cancel_booking')
]