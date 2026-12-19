from django.shortcuts import render
from django.db.models import Q, F, Count
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Event
from .serializers import EventSerializer


# Task 3: Optimized ORM Query
def active_events(request):
    events = Event.objects.filter(
        is_active=True
    ).select_related(
        'category',
        'organizer'
    ).prefetch_related(
        'attendees'
    )

    return render(request, 'events/event_list.html', {
        'events': events
    })


# Task 3: Q Objects
def search_events():
    return Event.objects.filter(
        Q(price__lt=50) |
        Q(category__slug='web-dev')
    )


# Task 3: F Expressions
def over_capacity_events():
    return Event.objects.annotate(
        registered_count=Count('attendees')
    ).filter(
        registered_count__gt=F('max_capacity')
    )


# Task 4: REST API ViewSet
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related(
        'category',
        'organizer'
    ).prefetch_related(
        'attendees'
    ).all()

    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    filter_backends = [
        SearchFilter,
        OrderingFilter
    ]

    search_fields = [
        'title',
        'description',
        'category__name'
    ]

    ordering_fields = [
        'price',
        'title'
    ]