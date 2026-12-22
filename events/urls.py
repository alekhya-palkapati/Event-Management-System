from django.urls import path
from . import views

urlpatterns=[
    path('',views.event_list,name='event_list'),
    path('add/',views.add_event,name='add_event'),
    path('detail/<int:id>/',views.event_detail,name='event_detail'),
    path('my_events/',views.my_events,name='my_events')
]