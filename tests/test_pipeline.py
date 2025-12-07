"""
Unit tests for bankruptcy prediction pipeline
Run with: pytest test_pipeline.py -v
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pytest
import joblib
import pandas as pd
import numpy as np
from utils.preprocessing import validate_input, prepare_features

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_DIR = os.path.join(BASE_DIR, 'model')

EXPECTED_FEATURES = [
    'industrial_risk', 'management_risk', 'financial_flexibility',
    'credibility', 'competitiveness', 'operating_risk'
]

@pytest.fixture
def load_model():
    """Fixture to load model with fallback to v3, v2, or v1"""
    model_paths = [
        os.path.join(MODEL_DIR, 'bankruptcy_model_v3.pkl'),
        os.path.join(MODEL_DIR, 'bankruptcy_model_v2.pkl'),
        os.path.join(MODEL_DIR, 'bankruptcy_model.pkl')
    ]
    
    for path in model_paths:
        if os.path.exists(path):
            return joblib.load(path)
    
    pytest.fail("No model file found")

@pytest.fixture
def load_features():
    """Fixture to load feature names"""
    features_path = os.path.join(MODEL_DIR, 'feature_names.pkl')
    if not os.path.exists(features_path):
        pytest.fail("Feature names file not found")
    return joblib.load(features_path)

@pytest.fixture
def valid_input():
    """Fixture for valid test input"""
    return pd.DataFrame([{
        'industrial_risk': 0.5,
        'management_risk': 1.0,
        'financial_flexibility': 0.0,
        'credibility': 0.5,
        'competitiveness': 0.0,
        'operating_risk': 1.0
    }])

class TestModelLoading:
    """Test model and feature loading"""
    
    def test_model_exists(self):
        """Test if at least one model file exists"""
        model_files = ['bankruptcy_model_v3.pkl', 'bankruptcy_model_v2.pkl', 'bankruptcy_model.pkl']
        exists = any(os.path.exists(os.path.join(MODEL_DIR, f)) for f in model_files)
        assert exists, "No model file found in model directory"
    
    def test_model_loads(self, load_model):
        """Test if model loads successfully"""
        assert load_model is not None
        assert hasattr(load_model, 'predict')
        assert hasattr(load_model, 'predict_proba')
    
    def test_features_load(self, load_features):
        """Test if feature names load correctly"""
        assert load_features is not None
        assert len(load_features) == 6
        assert all(f in load_features for f in EXPECTED_FEATURES)
    
    def test_metadata_optional(self):
        """Test metadata loading (optional)"""
        metadata_path = os.path.join(MODEL_DIR, 'model_metadata_v3.pkl')
        if os.path.exists(metadata_path):
            metadata = joblib.load(metadata_path)
            assert isinstance(metadata, dict)
            assert 'model_name' in metadata or 'model_version' in metadata

class TestPredictions:
    """Test model predictions"""
    
    def test_prediction_shape(self, load_model, valid_input):
        """Test prediction output shape"""
        prediction = load_model.predict(valid_input)
        probability = load_model.predict_proba(valid_input)
        
        assert prediction.shape == (1,)
        assert probability.shape == (1, 2)
        assert prediction[0] in [0, 1]
    
    def test_probability_range(self, load_model, valid_input):
        """Test probability values are in valid range"""
        probability = load_model.predict_proba(valid_input)
        
        assert np.all(probability >= 0)
        assert np.all(probability <= 1)
        assert np.allclose(probability.sum(axis=1), 1.0)
    
    def test_all_zeros(self, load_model):
        """Test prediction with all zero risk factors"""
        test_data = pd.DataFrame([{f: 0.0 for f in EXPECTED_FEATURES}])
        prediction = load_model.predict(test_data)
        probability = load_model.predict_proba(test_data)
        
        assert prediction[0] in [0, 1]
        assert probability.shape == (1, 2)
    
    def test_all_ones(self, load_model):
        """Test prediction with all maximum risk factors"""
        test_data = pd.DataFrame([{f: 1.0 for f in EXPECTED_FEATURES}])
        prediction = load_model.predict(test_data)
        probability = load_model.predict_proba(test_data)
        
        assert prediction[0] in [0, 1]
        assert probability.shape == (1, 2)
    
    def test_all_medium(self, load_model):
        """Test prediction with all medium risk factors"""
        test_data = pd.DataFrame([{f: 0.5 for f in EXPECTED_FEATURES}])
        prediction = load_model.predict(test_data)
        probability = load_model.predict_proba(test_data)
        
        assert prediction[0] in [0, 1]
        assert probability.shape == (1, 2)
    
    def test_multiple_predictions(self, load_model):
        """Test batch predictions"""
        test_data = pd.DataFrame([
            {f: 0.0 for f in EXPECTED_FEATURES},
            {f: 0.5 for f in EXPECTED_FEATURES},
            {f: 1.0 for f in EXPECTED_FEATURES}
        ])
        predictions = load_model.predict(test_data)
        probabilities = load_model.predict_proba(test_data)
        
        assert predictions.shape == (3,)
        assert probabilities.shape == (3, 2)
        assert all(p in [0, 1] for p in predictions)

class TestInputValidation:
    """Test input validation"""
    
    def test_valid_input(self, valid_input):
        """Test validation with valid input"""
        assert validate_input(valid_input) == True
    
    def test_missing_columns(self):
        """Test validation with missing columns"""
        invalid_data = pd.DataFrame([{'industrial_risk': 0.5}])
        with pytest.raises(ValueError, match="Missing required features"):
            validate_input(invalid_data)
    
    def test_invalid_values(self):
        """Test validation with out-of-range values"""
        invalid_data = pd.DataFrame([{f: 2.0 for f in EXPECTED_FEATURES}])
        with pytest.raises(ValueError, match="Invalid values"):
            validate_input(invalid_data)
    
    def test_negative_values(self):
        """Test validation with negative values"""
        invalid_data = pd.DataFrame([{f: -0.5 for f in EXPECTED_FEATURES}])
        with pytest.raises(ValueError, match="Invalid values"):
            validate_input(invalid_data)
    
    def test_nan_values(self):
        """Test validation with NaN values"""
        invalid_data = pd.DataFrame([{f: np.nan for f in EXPECTED_FEATURES}])
        with pytest.raises(ValueError, match="Invalid values"):
            validate_input(invalid_data)
    
    def test_empty_dataframe(self):
        """Test validation with empty dataframe"""
        empty_data = pd.DataFrame()
        with pytest.raises(ValueError, match="Missing required features"):
            validate_input(empty_data)

class TestPreprocessing:
    """Test preprocessing functions"""
    
    def test_prepare_features(self, valid_input):
        """Test feature preparation"""
        prepared = prepare_features(valid_input)
        assert isinstance(prepared, pd.DataFrame)
        assert all(col in prepared.columns for col in EXPECTED_FEATURES)
    
    def test_feature_order(self, valid_input, load_features):
        """Test that features are in correct order"""
        prepared = prepare_features(valid_input)
        assert list(prepared.columns) == load_features

if __name__ == "__main__":
    pytest.main([__file__, '-v', '--tb=short'])
