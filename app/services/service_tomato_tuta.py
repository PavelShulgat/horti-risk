import math
from typing import Dict
from app.services.base_service import BaseService

class TomatoTutaModel(BaseService):
    def run_model(self, data: Dict) -> Dict[str, float]:
        """
        Risk model for Tomato affected by Tuta absoluta.

        Input:
        - control_costs: cost of pest control (€)
        - price_per_unit: market price per kg/plant
        - expected_yield_per_plant: ideal yield per plant
        - number_of_plants: total plant count
        - cumulative_yield: harvested yield so far
        - crop_age: current crop age in days
        - r: pest population growth rate (optional, default 0.103)
        - d: delay in treatment effectiveness (optional, default 5.0 days)

        Output:
        - All stage thresholds and ET calculated from economic + biological data.
        """

        control_costs = data["control_costs"]
        price_per_unit = data["price_per_unit"]
        expected_yield_per_plant = data["expected_yield_per_plant"]
        number_of_plants = data["number_of_plants"]
        cumulative_yield = data["cumulative_yield"]
        crop_age = data["crop_age"]
        r = data.get("r", 0.103)
        d = data.get("d", 5.0)

        # Constants from research
        a = 0.057
        b = 0.025
        c = 0.466
        d_stage = 3.538

        denominator = price_per_unit * ((expected_yield_per_plant * number_of_plants) - cumulative_yield)
        if denominator <= 0:
            raise ValueError("Invalid input: Denominator must be greater than 0")
        
        # break-even point
        pr = control_costs / denominator

        if a - pr <= 0:
            raise ValueError(
                f"Invalid input: The control cost ({control_costs}) is too high relative to the potential remaining yield value ({denominator:.2f}). "
                f"Pr = {pr:.3f}, which must be less than {a:.3f} to calculate the vegetative threshold."
            )
        
        # vegetative threshold
        vegetative_stage_threshold = (math.log(a - pr) - math.log(a)) / -b

        if c - pr <= 0:
            raise ValueError(
                f"Invalid input: The control cost ({control_costs}) is too high relative to the potential remaining yield value ({denominator:.2f}). "
                f"Pr = {pr:.3f}, which must be less than {c:.3f} to calculate the production threshold."
            )
        
        # production threshold
        production_stage_threshold = (math.log(c - pr) - math.log(c)) / -d_stage

        # transition threshold
        transition_stage_threshold = vegetative_stage_threshold + ((crop_age - 50) * (production_stage_threshold - vegetative_stage_threshold)) / 40

        # decision threshold
        if crop_age <= 50:
            decision_threshold = vegetative_stage_threshold
        elif crop_age < 90:
            decision_threshold = transition_stage_threshold
        else:
            decision_threshold = production_stage_threshold

        economic_threshold = decision_threshold * math.exp(-r * d)

        return {
            "break_even_point": pr,
            "vegetative_threshold": vegetative_stage_threshold,
            "production_threshold": production_stage_threshold,
            "transition_threshold": transition_stage_threshold,
            "decision_threshold": decision_threshold,
            "economic_threshold": economic_threshold
        }