from typing import Dict
from app.services.base_service import BaseService

class CucumberTetranychusModel(BaseService):
    def run_model(self, data: Dict) -> Dict[str, float]:
        """
        Risk model for Cucumber affected by Tetranychus urticae (two-spotted spider mite).

        Input:
        - cost: cost of pest control (€)
        - value: market price per unit yield (€/kg)
        - I: injury caused per mite
        - D: damage multiplier (yield loss per unit injury)
        - K: control effectiveness (0–1 scale)

        Output:
        - economic_injury_level: calculated number of mites/plant at which damage outweighs control cost
        """

        cost = data["cost"]
        value = data["value"]
        I = data["I"]
        D = data["D"]
        K = data["K"]

        if any(v <= 0 for v in [cost, value, I, D, K]):
            raise ValueError("All input values except must be greater than 0")

        # Economic Injury Level (EIL)
        eil = cost / (value * I * D * K)
    
        return {
             "economic_injury_level": eil
        }
