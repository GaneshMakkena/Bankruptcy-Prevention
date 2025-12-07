# 🏗️ Technical Architecture

This document describes the technical architecture and implementation details of the Bankruptcy Prevention System.

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface                          │
│                   (Streamlit Web App)                        │
├─────────────────────────────────────────────────────────────┤
│                    Application Layer                         │
│                      (app/app.py)                           │
├───────────────┬─────────────────────────┬───────────────────┤
│   Preprocessing   │      Model Layer      │     Logging      │
│   (utils/)        │      (model/)         │     (logs/)      │
└───────────────┴─────────────────────────┴───────────────────┘
```

---

## Component Details

### 1. User Interface Layer

**File**: `app/app.py`

The Streamlit-based UI provides:

| Feature | Implementation |
|---------|----------------|
| Input Forms | Dropdown selectors for 6 risk factors |
| Prediction Display | Metrics, progress bars, styled alerts |
| Report Generation | Downloadable text reports |
| Session Management | Streamlit session state |
| Caching | `@st.cache_resource` for model loading |

**Key Functions:**
```python
load_model()    # Loads ML model with error handling
main()          # Main application entry point
```

---

### 2. Model Layer

**Directory**: `model/`

| File | Purpose | Format |
|------|---------|--------|
| `bankruptcy_model_v3.pkl` | XGBoost classifier model | Pickled scikit-learn/XGBoost |
| `feature_names.pkl` | Ordered feature list | Python list |
| `model_metadata_v3.pkl` | Model metadata | Python dict |

**Model Pipeline:**
```
Input Data → Validation → Feature Ordering → XGBoost Prediction → Probability Scores
```

---

### 3. Preprocessing Layer

**File**: `utils/preprocessing.py`

**Functions:**

| Function | Purpose | Returns |
|----------|---------|---------|
| `validate_input(data)` | Validates input DataFrame | `True` or raises exception |
| `prepare_features(data)` | Ensures correct feature order | Ordered DataFrame |

**Expected Features:**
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

**Valid Values**: `0.0` (Low), `0.5` (Medium), `1.0` (High)

---

### 4. Logging System

**Directory**: `logs/`

- **File**: `app.log`
- **Format**: `%(asctime)s - %(levelname)s - %(message)s`
- **Level**: INFO

Logged events:
- Model loading (success/failure)
- Prediction requests and results
- Errors and exceptions

---

## Data Flow

```
1. USER INPUT
   └── 6 risk factors (Low/Medium/High)
        ↓
2. INPUT PROCESSING         
   └── Convert to numeric (0.0, 0.5, 1.0)
        ↓
3. VALIDATION
   └── utils/preprocessing.validate_input()
        ↓
4. PREDICTION
   └── model.predict() → Binary class (0 or 1)
   └── model.predict_proba() → Probability scores
        ↓
5. OUTPUT
   └── Display: Status, Probability, Confidence
   └── Log: Record prediction
   └── Optional: Download report
```

---

## Machine Learning Model

### Training Data
- **Source**: `data/Bankruptcy (2).xlsx`
- **Features**: 6 risk indicators
- **Target**: Binary (Bankruptcy: Yes/No)

### Model Details
- **Algorithm**: XGBoost Classifier
- **Training**: See `notebooks/Bankruptcy-Prevention.ipynb`
- **Serialization**: joblib pickling

### Prediction Output
```python
{
    'prediction': 0 or 1,          # Binary class
    'probability': [P(0), P(1)],   # Class probabilities
    'confidence': max(P(0), P(1))  # Confidence score
}
```

---

## File Dependencies

```mermaid
graph TD
    A[app/app.py] --> B[model/*.pkl]
    A --> C[utils/preprocessing.py]
    A --> D[logs/app.log]
    E[tests/test_pipeline.py] --> B
    E --> C
    F[tests/test_basic.py] --> A
    F --> B
```

---

## Configuration

### Streamlit Config

```python
st.set_page_config(
    page_title="Bankruptcy Risk Predictor",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed"
)
```

### Model Loading Priority

The application attempts to load models in this order:
1. `bankruptcy_model_v3.pkl` (latest)
2. `bankruptcy_model_v2.pkl` (fallback)
3. `bankruptcy_model.pkl` (original)

---

## Error Handling

| Error Type | Handling |
|------------|----------|
| Model not found | FileNotFoundError logged, user notified |
| Invalid input | ValueError with specific message |
| Prediction failure | Exception logged, user error message |

---

## Extensions

### Adding New Features

1. Update `EXPECTED_FEATURES` in `utils/preprocessing.py`
2. Retrain model with new features
3. Update UI inputs in `app/app.py`
4. Update validation logic

### Changing Models

1. Train new model in notebooks
2. Save as `bankruptcy_model_v{N}.pkl`
3. Save feature names to `feature_names.pkl`
4. Application auto-loads newest version

---

## Performance

- **Model Loading**: Cached with `@st.cache_resource`
- **Prediction Time**: < 100ms per prediction
- **Memory**: ~50MB for model + dependencies
