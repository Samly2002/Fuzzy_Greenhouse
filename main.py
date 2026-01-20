"""
Mamdani Fuzzy Controller
"""

import numpy as np

class MamdaniController:
    def __init__(self):
        print("Mamdani Controller initialized")

    def control(self, temperature, humidity):
        """Simple fuzzy control logic"""
        # Example fuzzy rules
        if temperature < 18:
            heater = min(100, (18 - temperature) * 10)
            misting = 0
        elif temperature > 26:
            heater = 0
            misting = min(100, (temperature - 26) * 10)
        else:
            heater = 0
            misting = 0

        return heater, misting