
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
from .models import Ticket
from .serializers import TicketSerializer

class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all().order_by("-created_at")
    serializer_class = TicketSerializer

@api_view(["POST"])
def classify_ticket(request):
    # Dummy LLM response (replace with real LLM integration)
    return Response({
        "suggested_category": "technical",
        "suggested_priority": "medium"
    })

@api_view(["GET"])
def stats(request):
    total = Ticket.objects.count()
    open_count = Ticket.objects.filter(status="open").count()
    priority_breakdown = Ticket.objects.values("priority").annotate(count=Count("id"))
    category_breakdown = Ticket.objects.values("category").annotate(count=Count("id"))

    return Response({
        "total_tickets": total,
        "open_tickets": open_count,
        "priority_breakdown": list(priority_breakdown),
        "category_breakdown": list(category_breakdown),
    })
