from abc import ABC, abstractmethod
from typing import Dict

class BaseService(ABC):
    @abstractmethod
    def run_model(self, data: Dict) -> Dict:
        """
        Execute the risk model using input data.

        Parameters:
        - data (dict): Input parameters required for the model.

        Returns:
        - dict: A dictionary of calculated risk analysis outputs.
        """
        pass