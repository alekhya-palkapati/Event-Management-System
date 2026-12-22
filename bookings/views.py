from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from events.models import Event
from .models import Booking


@login_required
def book_event(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        number_of_tickets = int(request.POST.get('number_of_tickets'))

        if number_of_tickets <= 0:
            messages.error(request, 'Enter a valid number of tickets.')
        elif number_of_tickets > event.available_seats:
            messages.error(request, 'Not enough seats available.')
        else:
            Booking.objects.create(
                customer=request.user,
                event=event,
                number_of_tickets=number_of_tickets
            )

            event.available_seats -= number_of_tickets
            event.save()

            messages.success(request, 'Tickets booked successfully!')
            return redirect('event_list')

    return render(request, 'bookings/book_event.html', {'event': event})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(
        customer=request.user
    ).order_by('-booking_date')
    for booking in bookings:
        booking.total_price = (
            booking.event.ticket_price * booking.number_of_tickets
        )
    return render(
        request,
        'bookings/my_bookings.html',
        {'bookings': bookings}
    )

@login_required
def cancel_booking(request, id):
    booking = get_object_or_404(
        Booking,
        id=id,
        customer=request.user
    )

    if request.method == 'POST':
        event = booking.event
        event.available_seats += booking.number_of_tickets
        event.save()

        booking.delete()

        messages.success(request, 'Booking cancelled successfully!')

    return redirect('my_bookings')