from app.services.service_tomato_tuta import TomatoTutaModel

def test_tomato_model_valid_input():
    model = TomatoTutaModel()
    data = {
        "control_costs": 100,
        "price_per_unit": 2.5,
        "expected_yield_per_plant": 3,
        "number_of_plants": 1000,
        "cumulative_yield": 100,
        "crop_age": 60,
    }
    result = model.run_model(data)
    assert "economic_threshold" in result
    assert result["economic_threshold"] > 0

def test_invalid_denominator():
    model = TomatoTutaModel()
    data = {
        "control_costs": 100,
        "price_per_unit": 2.5,
        "expected_yield_per_plant": 3,
        "number_of_plants": 1000,
        "cumulative_yield": 3000,  # equals total yield
        "crop_age": 60,
    }
    try:
        model.run_model(data)
        assert False, "Expected ValueError for invalid denominator"
    except ValueError as e:
        assert "Denominator must be greater than 0" in str(e)

def test_invalid_pr_thresholds():
    model = TomatoTutaModel()
    data = {
        "control_costs": 10000,
        "price_per_unit": 0.1,
        "expected_yield_per_plant": 1,
        "number_of_plants": 100,
        "cumulative_yield": 10,
        "crop_age": 60,
    }
    try:
        model.run_model(data)
        assert False, "Expected ValueError for invalid Pr in log"
    except ValueError as e:
        assert "Invalid Pr: log" in str(e)

def test_missing_required_field():
    model = TomatoTutaModel()
    data = {
        "control_costs": 100,
        # price_per_unit is missing
        "expected_yield_per_plant": 3,
        "number_of_plants": 1000,
        "cumulative_yield": 100,
        "crop_age": 60,
    }
    try:
        model.run_model(data)
        assert False, "Expected KeyError for missing field"
    except KeyError:
        assert True

def test_zero_input_values():
    model = TomatoTutaModel()
    data = {
        "control_costs": 0,
        "price_per_unit": 2.5,
        "expected_yield_per_plant": 3,
        "number_of_plants": 1000,
        "cumulative_yield": 100,
        "crop_age": 60,
    }
    result = model.run_model(data)
    assert result["break_even_point"] == 0
