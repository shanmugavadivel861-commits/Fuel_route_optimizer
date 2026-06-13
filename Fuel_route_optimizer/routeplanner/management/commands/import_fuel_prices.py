import csv

from django.core.management.base import BaseCommand

from routeplanner.models import FuelStation


class Command(BaseCommand):
    help = "Import fuel stations"

    def handle(self, *args, **kwargs):

        file_path = "fuel_prices.csv"

        count = 0

        with open(file_path, encoding="utf-8-sig") as file:

            reader = csv.DictReader(file)

            
            for row in reader:

                FuelStation.objects.create(
                    opis_truckstop_id=row["OPIS Truckstop ID"],
                    truckstop_name=row["Truckstop Name"],
                    address=row["Address"],
                    city=row["City"],
                    state=row["State"],
                    rack_id=row["Rack ID"],
                    retail_price=row["Retail Price"],
                )

                count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Imported {count} fuel stations"
            )
        )



