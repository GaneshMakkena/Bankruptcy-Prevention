# 🔌 API Reference

This document provides the API reference for the Bankruptcy Prevention System's internal modules.

---

## Application Module

**File**: `app/app.py`

### Functions

#### `load_model()`

Loads the trained ML model with caching.

```python
@st.cache_resource
def load_model() -> tuple[Model, list, dict | None]
```

**Returns:**
| Value | Type | Description |
|-------|------|-------------|
| `model` | sklearn model | Trained XGBoost classifier |
| `features` | list | List of feature names |
| `metadata` | dict or None | Model metadata (optional) |

**Raises:**
- `FileNotFoundError` if no model file exists

---

#### `main()`

Main application entry point.

```python
def main() -> None
```

Runs the Streamlit application with:
- Page configuration
- Input forms
- Prediction logic
- Results display

---

## Preprocessing Module

**File**: `utils/preprocessing.py`

### Constants

```python
EXPECTED_FEATURES = [
    'industrial_risk',
    'management_risk', 
    'financial_flexibility',
    'credibility',
    'competitiveness',
    'operating_risk'
]
```

---

### Functions

#### `validate_input(data)`

Validates input data for model prediction.

```python
def validate_input(data: pd.DataFrame) -> bool
```

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `data` | DataFrame | Input data with risk factors |

**Returns:**
- `True` if validation passes

**Raises:**
| Exception | Condition |
|-----------|-----------|
| `TypeError` | Input is not a DataFrame |
| `ValueError` | Missing required features |
| `ValueError` | Invalid values (not 0, 0.5, or 1) |

**Example:**
```python
from utils.preprocessing import validate_input

data = pd.DataFrame([{
    'industrial_risk': 0.5,
    'management_risk': 1.0,
    'financial_flexibility': 0.0,
    'credibility': 0.5,
    'competitiveness': 0.0,
    'operating_risk': 1.0
}])

is_valid = validate_input(data)  # Returns True
```

---

#### `prepare_features(data)`

Prepares features in the correct order for model prediction.

```python
def prepare_features(data: pd.DataFrame) -> pd.DataFrame
```

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `data` | DataFrame | Input data with risk factors |

**Returns:**
- DataFrame with columns in correct order

**Raises:**
| Exception | Condition |
|-----------|-----------|
| `TypeError` | Input is not a DataFrame |

**Example:**
```python
from utils.preprocessing import prepare_features

prepared = prepare_features(data)
# Columns are now in EXPECTED_FEATURES order
```

---

## Model Interface

### Prediction Methods

The loaded model supports standard scikit-learn methods:

#### `model.predict(X)`

```python
predictions = model.predict(input_df)
# Returns: numpy array of shape (n_samples,)
# Values: 0 (no bankruptcy risk) or 1 (bankruptcy risk)
```

#### `model.predict_proba(X)`

```python
probabilities = model.predict_proba(input_df)
# Returns: numpy array of shape (n_samples, 2)
# probabilities[:, 0] = P(no risk)
# probabilities[:, 1] = P(risk)
```

---

## Input/Output Specification

### Input Format

```python
{
    'industrial_risk': float,       # 0.0, 0.5, or 1.0
    'management_risk': float,       # 0.0, 0.5, or 1.0
    'financial_flexibility': float, # 0.0, 0.5, or 1.0
    'credibility': float,           # 0.0, 0.5, or 1.0
    'competitiveness': float,       # 0.0, 0.5, or 1.0
    'operating_risk': float         # 0.0, 0.5, or 1.0
}
```

### Output Format

```python
{
    'prediction': int,      # 0 or 1
    'probability': list,    # [P(0), P(1)]
    'status': str,          # "Stable" or "At Risk"
    'confidence': float     # max(probability) * 100
}
```

---

## Usage Example

```python
import joblib
import pandas as pd
from utils.preprocessing import validate_input, prepare_features

# Load model
model = joblib.load('model/bankruptcy_model_v3.pkl')
features = joblib.load('model/feature_names.pkl')

# Create input
input_data = pd.DataFrame([{
    'industrial_risk': 1.0,
    'management_risk': 0.5,
    'financial_flexibility': 0.0,
    'credibility': 0.5,
    'competitiveness': 1.0,
    'operating_risk': 0.5
}])

# Validate
validate_input(input_data)

# Prepare features
prepared = prepare_features(input_data)

# Predict
prediction = model.predict(prepared)[0]
probability = model.predict_proba(prepared)[0]

print(f"Prediction: {'At Risk' if prediction == 1 else 'Stable'}")
print(f"Risk Probability: {probability[1]:.1%}")
```

---

## Error Codes

| Error | Description | Solution |
|-------|-------------|----------|
| `FileNotFoundError` | Model file not found | Check model/ directory |
| `TypeError` | Invalid input type | Ensure input is DataFrame |
| `ValueError: Missing features` | Required columns missing | Include all 6 risk factors |
| `ValueError: Invalid values` | Values not in {0, 0.5, 1} | Use only valid risk levels |
