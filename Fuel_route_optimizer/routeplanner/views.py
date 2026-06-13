from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RouteRequestSerializer, RouteOptimizationSerializer
from .services.routing import RoutingService
from .services.optimizer import FuelOptimizer


def home(request):
    return render(request, "index.html")


class HealthCheck(APIView):

    def get(self, request):
        return Response({
            "status": "working"
        })
    
class RouteView(APIView):

    def post(self, request):

        start = request.data.get("start")
        end = request.data.get("end")

        data = RoutingService.get_route(
            start=start,
            end=end
        )

        return Response(data)
    

    
class RouteView(APIView):

    def post(self, request):

        serializer = RouteRequestSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        route = RoutingService.get_route(
            start=data["start"],
            end=data["end"]
        )

        summary = route["routes"][0]["summary"]

        return Response({
            "distance_meters": summary["distance"],
            "duration_seconds": summary["duration"]
        })

        return Response(
            route,
            status=status.HTTP_200_OK
        )
    
class OptimizeRouteView(APIView):

    def post(self, request):

        serializer = RouteOptimizationSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        result = FuelOptimizer.optimize_route(
            serializer.validated_data["start"],
            serializer.validated_data["end"]
        )

        return Response({
    "distance_miles": result["distance_miles"],
    "gallons_needed": result["gallons_needed"],
    "fuel_stops_required": result["fuel_stops_required"],
    "estimated_fuel_cost": result["estimated_fuel_cost"],
    "recommended_stations": [
        {
            "truckstop_name": station.truckstop_name,
            "city": station.city,
            "state": station.state,
            "retail_price": float(station.retail_price)
        }
        for station in result["stations"]
    ]
})
    
    
