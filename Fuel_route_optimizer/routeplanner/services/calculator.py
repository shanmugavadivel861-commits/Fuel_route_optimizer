class FuelCostCalculator:

    MPG = 10
    MAX_RANGE = 500

    @classmethod
    def calculate(cls, distance_miles):

        gallons_needed = round(
            distance_miles / cls.MPG,
            2
        )

        fuel_stops_required = int(
            distance_miles // cls.MAX_RANGE
        )

        return {
            "distance_miles": round(distance_miles, 2),
            "gallons_needed": gallons_needed,
            "fuel_stops_required": fuel_stops_required
        }