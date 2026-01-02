from rest_framework import viewsets
from .models import Site
from .serializers import SiteSerializer

class SiteViewSet(viewsets.ModelViewSet):
    """
    A single viewset for viewing and editing site instances.
    This replaces BOTH previous views.
    """
    queryset = Site.objects.all()
    serializer_class = SiteSerializer