from app.services.service_cucumber_tetranychus import CucumberTetranychusModel
import pytest

def test_cucumber_model_valid_input():
    model = CucumberTetranychusModel()
    data = {
        "cost": 50,
        "value": 2.0,
        "I": 0.1,
        "D": 0.2,
        "K": 0.9,
    }
    result = model.run_model(data)
    assert "economic_injury_level" in result
    assert result["economic_injury_level"] > 0

@pytest.mark.parametrize("field,value", [
    ("cost", 0),
    ("value", -1),
    ("I", 0),
    ("D", 0),
    ("K", -0.1),
])
def test_invalid_inputs(field, value):
    model = CucumberTetranychusModel()
    valid_data = {
        "cost": 50,
        "value": 2.0,
        "I": 0.1,
        "D": 0.2,
        "K": 0.9,
    }
    valid_data[field] = value
    with pytest.raises(ValueError, match="greater than 0"):
        model.run_model(valid_data)

def test_min_valid_input():
    model = CucumberTetranychusModel()
    data = {
        "cost": 0.01,
        "value": 0.01,
        "I": 0.01,
        "D": 0.01,
        "K": 0.01,
    }
    result = model.run_model(data)
    assert result["economic_injury_level"] > 0

def test_missing_field_in_cucumber():
    model = CucumberTetranychusModel()
    data = {
        "cost": 50,
        "value": 2.0,
        "I": 0.1,
        # D missing
        "K": 0.9,
    }
    try:
        model.run_model(data)
        assert False, "Expected KeyError for missing field"
    except KeyError:
        assert True

