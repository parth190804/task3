import unittest
from src.processor import transform_weather_data

class TestWeatherProcessor(unittest.TestCase):
    def test_transformation(self):
        # Mock data mimicking OpenWeatherMap response
        mock_raw = {
            'name': 'Surat',
            'main': {'temp': 308.15, 'humidity': 40},
            'weather': [{'description': 'clear sky'}],
            'wind': {'speed': 5.5}
        }
        result = transform_weather_data(mock_raw)
        self.assertEqual(result['city'], 'Surat')
        self.assertEqual(result['temp'], 35.0) # 308.15K - 273.15

if __name__ == '__main__':
    unittest.main()