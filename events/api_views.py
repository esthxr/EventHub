from rest_framework import viewsets
from .models import Event
from .serializers import EventSerializer

class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.select_related(
            'category',
            'organizer'
        ).prefetch_related('attendees')

        category = self.request.query_params.get('category')
        search = self.request.query_params.get('search')

        if category:
            queryset = queryset.filter(category__slug=category)

        if search:
            queryset = queryset.filter(title__icontains=search)

        return queryset