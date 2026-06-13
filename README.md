# Fuel_route_optimizer
# Overview
This project is a Django REST API that helps optimize fuel stops for a truck route.
Given a start location and destination, the API:
•	Calculates the driving route using OpenRouteService.
•	Calculates total distance.
•	Calculates fuel required based on vehicle mileage.
•	Determines the number of fuel stops required.
•	Finds fuel stations along the route corridor.
•	Recommends the cheapest fuel stations.
________________________________________
# Tech Stack
•	Python 3.14
•	Django
•	Django REST Framework
•	SQLite
•	OpenRouteService API
________________________________________
# Project Structure
fuel_optimizer/
│
├── fuel_optimizer/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── routeplanner/
│   ├── management/
│   │   └── commands/
│   │       ├── import_fuel_prices.py
│   │       ├── extract_cities.py
│   │       └── load_city_coordinates.py
│   │
│   ├── services/
│   │   ├── routing.py
│   │   ├── calculator.py
│   │   └── optimizer.py
│   │
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── fuel_prices.csv
├── uscities.csv
├── db.sqlite3
├── manage.py
└── README.md
________________________________________
# Installation
1. Clone Repository
git clone <repository-url>
cd Spotter
2. Create Virtual Environment
python -m venv .venv
3. Activate Virtual Environment
Windows:
.venv\Scripts\activate
4. Install Dependencies
pip install django
pip install djangorestframework
pip install requests
pip install python-dotenv
________________________________________
# Environment Variables
Create a .env file:
ORS_API_KEY=YOUR_OPENROUTESERVICE_API_KEY
________________________________________
# Database Setup
Create migrations:
python manage.py makemigrations
Apply migrations:
python manage.py migrate
________________________________________
# Import Fuel Data
Place the fuel CSV file in the project root.
python manage.py import_fuel_prices
Expected:
Imported 8151 fuel stations
________________________________________
# Extract Cities
python manage.py extract_cities
Expected:
Created 4275 unique cities
________________________________________
# Load City Coordinates
Place uscities.csv in the project root.
python manage.py load_city_coordinates
Expected:
Updated 3070 city locations
________________________________________
# Run Server
python manage.py runserver
Server:
http://127.0.0.1:8000/
________________________________________
# API Endpoint
Optimize Route
POST
/api/optimize-route/
Request
{
    "start": [-96.7970, 32.7767],
    "end": [-74.0060, 40.7128]
}
Sample Response
{
    "distance_miles": 1549.04,
    "gallons_needed": 154.9,
    "fuel_stops_required": 3,
    "recommended_stations": [
        {
            "truckstop_name": "CIRCLE K #2706340",
            "city": "Canton",
            "state": "TX",
            "retail_price": 2.78
        }
    ]
}
________________________________________
# Assumptions
•	Vehicle mileage is 10 MPG.
•	Maximum driving range is 500 miles per tank.
•	Fuel stations are selected from cities located within the route corridor.
•	Fuel prices are loaded from the provided CSV file.
•	Route distance is calculated using OpenRouteService.
________________________________________
# Services
RoutingService
Responsible for:
•	Route generation
•	Distance calculation
•	OpenRouteService integration
FuelCostCalculator
Responsible for:
•	Fuel consumption calculation
•	Fuel stop calculation
FuelOptimizer
Responsible for:
•	Route corridor filtering
•	Fuel station filtering
•	Cheapest station selection
________________________________________
# Future Improvements
•	Select fuel stops based on exact route position.
•	Add PostgreSQL support.
•	Add caching.
•	Add authentication.
•	Add automated tests.
•	Improve station recommendation accuracy.
________________________________________
# Author
Shanmugavadivel
Backend Developer (Python/Django)
