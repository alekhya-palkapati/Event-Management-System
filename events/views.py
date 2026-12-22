from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event
from django.shortcuts import get_object_or_404




def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/event_list.html', {'events': events})


@login_required
def add_event(request):
    if request.user.userprofile.role !='Organizer':
        return redirect('event_list')

    if request.method == 'POST':

        title = request.POST.get('title')
        description = request.POST.get('description')
        category = request.POST.get('category')
        venue = request.POST.get('venue')
        event_date = request.POST.get('event_date')
        event_time = request.POST.get('event_time')
        ticket_price = request.POST.get('ticket_price')
        available_seats = request.POST.get('available_seats')
        image = request.FILES.get('image')

        Event.objects.create(
            organizer=request.user,
            title=title,
            description=description,
            category=category,
            venue=venue,
            event_date=event_date,
            event_time=event_time,
            ticket_price=ticket_price,
            available_seats=available_seats,
            image=image
        )

        messages.success(request, 'Event added successfully!')
        return redirect('event_list')

    return render(request, 'events/add_event.html')

def event_detail(request, id):
    event = get_object_or_404(Event, id=id)
    return render(request, 'events/event_detail.html', {'event': event})

@login_required
def my_events(request):
    events = Event.objects.filter(organizer=request.user)
    return render(request, 'events/my_events.html', {'events': events})


