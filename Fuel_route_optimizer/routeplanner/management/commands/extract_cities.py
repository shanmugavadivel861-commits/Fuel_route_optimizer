from django.core.management.base import BaseCommand

from routeplanner.models import FuelStation
from routeplanner.models import CityLocation


class Command(BaseCommand):

    help = "Extract unique cities"

    def handle(self, *args, **kwargs):

        cities = (
            FuelStation.objects
            .values("city", "state")
            .distinct()
        )

        count = 0

        for item in cities:

            CityLocation.objects.get_or_create(
                city=item["city"],
                state=item["state"]
            )

            count += 1

        print(
            f"Created {count} unique cities"
        )