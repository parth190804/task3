import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# Keep this list for the automated pipeline we will build later
CITIES = ["Valsad","Surat", "Mumbai", "Delhi", "Bangalore", "Chennai","Kolkata", "Hyderabad", "Pune", "Ahmedabad", "Jaipur","Tokyo","Berlin","New York","London","Paris","Sydney","Moscow","Dubai","Singapore","Hong Kong","Toronto"]