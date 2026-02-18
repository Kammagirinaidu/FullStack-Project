
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tickets.views import TicketViewSet, classify_ticket, stats

router = DefaultRouter()
router.register(r'tickets', TicketViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/tickets/classify/", classify_ticket),
    path("api/tickets/stats/", stats),
]
