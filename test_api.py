import numpy as np
from pathlib import Path
from inference.gw_ensemble_forecaster import GroundwaterEnsembleForecaster

# Test the forecaster directly
forecaster = GroundwaterEnsembleForecaster(Path(__file__).parent)

try:
    result = forecaster.predict(
        station_id=338,
        gw_history_7days=np.array([10.2, 10.1, 10.0, 9.9, 9.8, 9.7, 9.6], dtype=float),
        rainfall_30d=None,
        temp_mean=None,
        temp_range=None,
        pet_7d=None,
    )
    print("Success!")
    print(f"Result keys: {result.keys()}")
    print(f"Forecast mean: {result['forecast_mean']}")
    print(f"Forecast type: {type(result['forecast_30day'])}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
