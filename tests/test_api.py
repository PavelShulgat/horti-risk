import requests

# def test_api_tomato_tuta():
#     url = "http://<your-front-door-or-ingress>/risk-analysis/tomato/tuta_absoluta"
#     payload = {
#         "control_costs": 100,
#         "price_per_unit": 2.5,
#         "expected_yield_per_plant": 3,
#         "number_of_plants": 1000,
#         "cumulative_yield": 100,
#         "crop_age": 60,
#     }

#     response = requests.post(url, json=payload)
#     assert response.status_code == 200
#     data = response.json()
#     assert "economic_threshold" in data
