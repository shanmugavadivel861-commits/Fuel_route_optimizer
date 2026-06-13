import csv

from django.core.management.base import BaseCommand

from routeplanner.models import CityLocation


class Command(BaseCommand):

    help = "Load coordinates into CityLocation"

    def handle(self, *args, **kwargs):

        file_path = "uscities.csv"

        updated = 0

        with open(file_path, encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            for row in reader:

                city = row["city"].strip()
                state = row["state_id"].strip()

                locations = CityLocation.objects.filter(
                    city__iexact=city,
                    state__iexact=state
                )

                count = locations.update(
                    latitude=float(row["lat"]),
                    longitude=float(row["lng"])
                )

                updated += count

        self.stdout.write(
            self.style.SUCCESS(
                f"Updated {updated} city locations"
            )
        )