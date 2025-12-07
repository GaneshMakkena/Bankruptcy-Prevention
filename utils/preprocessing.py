import pandas as pd

EXPECTED_FEATURES = [
    'industrial_risk', 'management_risk', 'financial_flexibility',
    'credibility', 'competitiveness', 'operating_risk'
]

def validate_input(data):
    """Validates the input data for the model."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    missing_features = set(EXPECTED_FEATURES) - set(data.columns)
    if missing_features:
        raise ValueError(f"Missing required features: {', '.join(missing_features)}")

    for feature in EXPECTED_FEATURES:
        if not pd.api.types.is_numeric_dtype(data[feature]):
            raise TypeError(f"Feature '{feature}' must be numeric.")
        if not data[feature].isin([0, 0.5, 1]).all():
            raise ValueError(f"Invalid values in feature '{feature}'. Allowed values are 0, 0.5, 1.")

    return True

def prepare_features(data):
    """Prepares the features for the model."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    # Ensure the columns are in the correct order
    return data[EXPECTED_FEATURES]