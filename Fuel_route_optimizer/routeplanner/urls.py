from django.urls import path
from .views import HealthCheck ,RouteView, OptimizeRouteView

urlpatterns = [
    path("health/",HealthCheck.as_view()),
    path("route/", RouteView.as_view()),
    path("optimize-route/", OptimizeRouteView.as_view()),
]