from routeplanner.models import FuelStation , CityLocation 
from routeplanner.services.routing import RoutingService
from routeplanner.services.calculator import FuelCostCalculator
from django.db.models import Q


class FuelOptimizer:

    @staticmethod
    def get_cities_in_bbox(bbox):

        min_lon, min_lat, max_lon, max_lat = bbox

        return CityLocation.objects.filter(
            longitude__gte=min_lon,
            longitude__lte=max_lon,
            latitude__gte=min_lat,
            latitude__lte=max_lat,
            latitude__isnull=False,
            longitude__isnull=False,
        )

    @staticmethod
    def get_stations_in_cities(cities):
        city_names = cities.values_list(
        "city",
        flat=True
    )
        return FuelStation.objects.filter(
        city__in=city_names
    )


    @staticmethod
    def get_cheapest_route_stations(stations, limit=10):

        return stations.order_by(
            "retail_price"
        )[:limit]
    

    @staticmethod
    def optimize_route(start, end):

        route = RoutingService.get_route(
            start,
            end
        )

        bbox = route["bbox"] if "bbox" in route else route["routes"][0]["bbox"]

        distance_meters = route["routes"][0]["summary"]["distance"]

        distance_miles = distance_meters / 1609.34

        fuel_data = FuelCostCalculator.calculate(distance_miles)

        cities = FuelOptimizer.get_cities_in_bbox(bbox)

        stations = FuelOptimizer.get_stations_in_cities(cities)

        fuel_stops_required=fuel_data["fuel_stops_required"]

        cheapest = FuelOptimizer.get_cheapest_route_stations(
            stations,
            limit=fuel_stops_required)


        price = [
            float(station.retail_price)
            for station in cheapest
        ]

        average_price = sum(price) / len(price)

        estimated_fuel_cost = (fuel_data["gallons_needed"] * average_price)

        

        

        return {
            "distance_miles": fuel_data["distance_miles"],
            "gallons_needed": fuel_data["gallons_needed"],
            "fuel_stops_required": fuel_data["fuel_stops_required"],
            "estimated_fuel_cost":round(estimated_fuel_cost, 2),
            "stations": cheapest
        }
        


