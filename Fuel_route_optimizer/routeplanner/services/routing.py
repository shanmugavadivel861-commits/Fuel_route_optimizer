import requests
from django.conf import settings


class RoutingService:

    @staticmethod
    def get_route(start, end):

        url = "https://api.openrouteservice.org/v2/directions/driving-car"

        headers = {
            "Authorization": settings.ORS_API_KEY,
            "Content-Type": "application/json"
        }

        payload = {
            "coordinates": [
                start,
                end
            ]
        
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload
        )
        

        response.raise_for_status()

        return response.json()


