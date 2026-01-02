from rest_framework import viewsets
from .models import Feedback
from .serializers import FeedbackSerializer # We'll make this next

class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all().order_by('-created_at')
    serializer_class = FeedbackSerializer

    def get_queryset(self):
        # Allow filtering: /api/feedback/?site_id=1
        queryset = Feedback.objects.all()
        site_id = self.request.query_params.get('site_id')
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        return queryset