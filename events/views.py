from django.db.models import Q, F, Count
from .models import Event

# Query 1: Events with price below 50 OR category slug is web-dev
def get_filtered_events():
    return Event.objects.filter(
        Q(price__lt=50) | Q(category__slug='web-dev')
    )

# Query 2: Events where attendees exceed maximum capacity
def get_over_capacity_events():
    return Event.objects.annotate(
        attendee_count=Count('attendees')
    ).filter(
        attendee_count__gt=F('max_capacity')
    )
