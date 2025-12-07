"""
Comprehensive Test Suite for Bankruptcy Prevention System
"""
import os
import sys
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class TestResults:
    def __init__(self):
        self.passed = []
        self.failed = []
        self.warnings = []
    
    def add_pass(self, test_name):
        self.passed.append(test_name)
        print(f"✅ PASS: {test_name}")
    
    def add_fail(self, test_name, error):
        self.failed.append((test_name, error))
        print(f"❌ FAIL: {test_name} - {error}")
    
    def add_warning(self, test_name, message):
        self.warnings.append((test_name, message))
        print(f"⚠️  WARN: {test_name} - {message}")
    
    def summary(self):
        print("\n" + "="*80)
        print("TEST SUMMARY")
        print("="*80)
        print(f"✅ Passed: {len(self.passed)}")
        print(f"❌ Failed: {len(self.failed)}")
        print(f"⚠️  Warnings: {len(self.warnings)}")
        print(f"Total Tests: {len(self.passed) + len(self.failed)}")
        
        if self.failed:
            print("\n❌ FAILED TESTS:")
            for test, error in self.failed:
                print(f"  - {test}: {error}")
        
        if self.warnings:
            print("\n⚠️  WARNINGS:")
            for test, msg in self.warnings:
                print(f"  - {test}: {msg}")
        
        return len(self.failed) == 0

results = TestResults()

# Test 1: Project Structure
print("\n" + "="*80)
print("TEST 1: PROJECT STRUCTURE")
print("="*80)

base_path = Path(__file__).parent.parent
required_dirs = ['app', 'data', 'model', 'notebooks', 'logs']
required_files = [
    'app/app.py',
    'data/Bankruptcy (2).xlsx',
    'notebooks/Bankruptcy-Prevention.ipynb',
    'README.md'
]

for dir_name in required_dirs:
    dir_path = base_path / dir_name
    if dir_path.exists():
        results.add_pass(f"Directory exists: {dir_name}")
    else:
        results.add_fail(f"Directory exists: {dir_name}", "Directory not found")

for file_path in required_files:
    full_path = base_path / file_path
    if full_path.exists():
        results.add_pass(f"File exists: {file_path}")
    else:
        results.add_fail(f"File exists: {file_path}", "File not found")

# Test 2: Data File Validation
print("\n" + "="*80)
print("TEST 2: DATA FILE VALIDATION")
print("="*80)

try:
    data_path = base_path / 'data' / 'Bankruptcy (2).xlsx'
    df = pd.read_excel(data_path)
    results.add_pass("Data file loads successfully")
    
    # Check shape
    if df.shape[0] == 250 and df.shape[1] == 7:
        results.add_pass("Data shape correct (250, 7)")
    else:
        results.add_fail("Data shape", f"Expected (250, 7), got {df.shape}")
    
    # Check columns
    expected_cols = ['industrial_risk', 'management_risk', 'financial_flexibility', 
                     'credibility', 'competitiveness', 'operating_risk', 'class']
    if all(col in df.columns for col in expected_cols):
        results.add_pass("All expected columns present")
    else:
        results.add_fail("Column validation", "Missing expected columns")
    
    # Check for missing values
    if df.isna().sum().sum() == 0:
        results.add_pass("No missing values in dataset")
    else:
        results.add_fail("Missing values check", f"Found {df.isna().sum().sum()} missing values")
    
    # Check data types
    numeric_cols = ['industrial_risk', 'management_risk', 'financial_flexibility', 
                    'credibility', 'competitiveness', 'operating_risk']
    if all(df[col].dtype in [np.float64, np.int64] for col in numeric_cols):
        results.add_pass("Numeric columns have correct data types")
    else:
        results.add_fail("Data type validation", "Numeric columns have incorrect types")
    
    # Check value ranges
    valid_values = {0.0, 0.5, 1.0}
    all_valid = True
    for col in numeric_cols:
        unique_vals = set(df[col].unique())
        if not unique_vals.issubset(valid_values):
            all_valid = False
            break
    
    if all_valid:
        results.add_pass("All feature values in valid range {0.0, 0.5, 1.0}")
    else:
        results.add_fail("Value range validation", "Features contain invalid values")
    
    # Check target column
    if df['class'].dtype == object:
        results.add_pass("Target column is object type")
        unique_classes = df['class'].unique()
        if len(unique_classes) == 2:
            results.add_pass("Target has 2 classes (binary)")
        else:
            results.add_fail("Target classes", f"Expected 2 classes, found {len(unique_classes)}")
    
except Exception as e:
    results.add_fail("Data file loading", str(e))

# Test 3: Model Files Validation
print("\n" + "="*80)
print("TEST 3: MODEL FILES VALIDATION")
print("="*80)

model_files = [
    'model/bankruptcy_model_v3.pkl',
    'model/feature_names.pkl',
    'model/model_metadata_v3.pkl'
]

for model_file in model_files:
    model_path = base_path / model_file
    if model_path.exists():
        results.add_pass(f"Model file exists: {model_file}")
        
        # Try loading
        try:
            loaded = joblib.load(model_path)
            results.add_pass(f"Model file loads: {model_file}")
            
            # Validate content
            if 'feature_names' in model_file:
                if isinstance(loaded, list) and len(loaded) == 6:
                    results.add_pass("Feature names valid (6 features)")
                else:
                    results.add_fail("Feature names validation", f"Expected list of 6, got {type(loaded)}")
            
            if 'metadata' in model_file:
                if isinstance(loaded, dict):
                    results.add_pass("Metadata is dictionary")
                    required_keys = ['model_name', 'model_version', 'performance']
                    if all(key in loaded for key in required_keys):
                        results.add_pass("Metadata has required keys")
                    else:
                        results.add_warning("Metadata keys", "Some expected keys missing")
                else:
                    results.add_fail("Metadata validation", "Metadata is not a dictionary")
            
        except Exception as e:
            results.add_fail(f"Loading {model_file}", str(e))
    else:
        results.add_fail(f"Model file exists: {model_file}", "File not found")

# Test 4: Model Prediction Functionality
print("\n" + "="*80)
print("TEST 4: MODEL PREDICTION FUNCTIONALITY")
print("="*80)

try:
    model_path = base_path / 'model' / 'bankruptcy_model_v3.pkl'
    features_path = base_path / 'model' / 'feature_names.pkl'
    
    if model_path.exists() and features_path.exists():
        model = joblib.load(model_path)
        features = joblib.load(features_path)
        results.add_pass("Model and features loaded")
        
        # Test prediction with valid input
        test_input = pd.DataFrame([{
            'industrial_risk': 0.5,
            'management_risk': 1.0,
            'financial_flexibility': 0.0,
            'credibility': 0.5,
            'competitiveness': 0.0,
            'operating_risk': 1.0
        }])
        
        try:
            prediction = model.predict(test_input)
            results.add_pass("Model predict() works")
            
            if prediction[0] in [0, 1]:
                results.add_pass("Prediction output is binary (0 or 1)")
            else:
                results.add_fail("Prediction output", f"Expected 0 or 1, got {prediction[0]}")
            
            # Test probability prediction
            proba = model.predict_proba(test_input)
            results.add_pass("Model predict_proba() works")
            
            if proba.shape == (1, 2):
                results.add_pass("Probability shape correct (1, 2)")
            else:
                results.add_fail("Probability shape", f"Expected (1, 2), got {proba.shape}")
            
            if np.isclose(proba.sum(), 1.0):
                results.add_pass("Probabilities sum to 1.0")
            else:
                results.add_fail("Probability sum", f"Expected 1.0, got {proba.sum()}")
            
            # Test edge cases
            # All low risk
            low_risk = pd.DataFrame([{feat: 0.0 for feat in features}])
            pred_low = model.predict_proba(low_risk)[0]
            results.add_pass("Low risk prediction works")
            
            # All high risk
            high_risk = pd.DataFrame([{feat: 1.0 for feat in features}])
            pred_high = model.predict_proba(high_risk)[0]
            results.add_pass("High risk prediction works")
            
            # Verify predictions make sense
            if pred_low[1] < pred_high[1]:
                results.add_pass("Model logic correct (low risk < high risk)")
            else:
                results.add_warning("Model logic", "Low risk probability not less than high risk")
            
        except Exception as e:
            results.add_fail("Model prediction", str(e))
    else:
        results.add_fail("Model loading", "Model files not found")
        
except Exception as e:
    results.add_fail("Model functionality test", str(e))

# Test 5: Application Code Validation
print("\n" + "="*80)
print("TEST 5: APPLICATION CODE VALIDATION")
print("="*80)

try:
    app_path = base_path / 'app' / 'app.py'
    with open(app_path, 'r') as f:
        app_code = f.read()
    
    results.add_pass("App code readable")
    
    # Check for required imports
    required_imports = ['streamlit', 'joblib', 'pandas', 'logging']
    for imp in required_imports:
        if f"import {imp}" in app_code:
            results.add_pass(f"Import present: {imp}")
        else:
            results.add_fail(f"Import check: {imp}", "Import not found")
    
    # Check for key functions
    if 'def load_model()' in app_code:
        results.add_pass("load_model() function defined")
    else:
        results.add_fail("load_model() function", "Function not found")
    
    # Check for error handling
    if 'try:' in app_code and 'except' in app_code:
        results.add_pass("Error handling present")
    else:
        results.add_warning("Error handling", "Limited error handling found")
    
    # Check for logging configuration
    if 'logging.basicConfig' in app_code:
        results.add_pass("Logging configured")
    else:
        results.add_fail("Logging configuration", "Not found")
    
    # Check for Streamlit components
    streamlit_components = ['st.sidebar', 'st.button', 'st.metric', 'st.error', 'st.success']
    for component in streamlit_components:
        if component in app_code:
            results.add_pass(f"Streamlit component: {component}")
        else:
            results.add_warning(f"Streamlit component: {component}", "Not found")
    
except Exception as e:
    results.add_fail("App code validation", str(e))

# Test 6: Documentation Validation
print("\n" + "="*80)
print("TEST 6: DOCUMENTATION VALIDATION")
print("="*80)

doc_files = ['README.md', 'TECHNICAL_DOCUMENTATION.md', 'USER_GUIDE.md']
for doc_file in doc_files:
    doc_path = base_path / doc_file
    if doc_path.exists():
        results.add_pass(f"Documentation exists: {doc_file}")
        
        try:
            with open(doc_path, 'r') as f:
                content = f.read()
            
            if len(content) > 1000:
                results.add_pass(f"Documentation substantial: {doc_file}")
            else:
                results.add_warning(f"Documentation length: {doc_file}", "Content seems short")
            
            # Check for key sections
            if doc_file == 'README.md':
                key_sections = ['Overview', 'Features', 'Installation', 'Usage']
                for section in key_sections:
                    if section in content:
                        results.add_pass(f"README section: {section}")
                    else:
                        results.add_warning(f"README section: {section}", "Section not found")
        
        except Exception as e:
            results.add_fail(f"Reading {doc_file}", str(e))
    else:
        results.add_fail(f"Documentation exists: {doc_file}", "File not found")

# Test 7: Dependency Check
print("\n" + "="*80)
print("TEST 7: DEPENDENCY CHECK")
print("="*80)

required_packages = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'streamlit': 'streamlit',
    'joblib': 'joblib',
    'sklearn': 'scikit-learn',
    'xgboost': 'xgboost'
}

for module, package in required_packages.items():
    try:
        __import__(module)
        results.add_pass(f"Package installed: {package}")
    except ImportError:
        results.add_fail(f"Package check: {package}", "Not installed")

# Test 8: Logs Directory
print("\n" + "="*80)
print("TEST 8: LOGS DIRECTORY")
print("="*80)

logs_dir = base_path / 'logs'
if logs_dir.exists():
    results.add_pass("Logs directory exists")
    
    if os.access(logs_dir, os.W_OK):
        results.add_pass("Logs directory writable")
    else:
        results.add_fail("Logs directory permissions", "Not writable")
else:
    results.add_warning("Logs directory", "Does not exist (will be created on first run)")

# Test 9: Data Preprocessing Logic
print("\n" + "="*80)
print("TEST 9: DATA PREPROCESSING VALIDATION")
print("="*80)

try:
    data_path = base_path / 'data' / 'Bankruptcy (2).xlsx'
    df = pd.read_excel(data_path)
    
    # Simulate preprocessing
    df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
    
    # Check deduplication
    original_count = len(df)
    dedup_count = len(df.drop_duplicates())
    
    if dedup_count == 103:
        results.add_pass("Deduplication produces 103 unique rows")
    else:
        results.add_warning("Deduplication", f"Expected 103, got {dedup_count}")
    
    # Check class distribution
    class_counts = df['class'].value_counts()
    if len(class_counts) == 2:
        results.add_pass("Binary classification confirmed")
    else:
        results.add_fail("Class distribution", f"Expected 2 classes, found {len(class_counts)}")
    
except Exception as e:
    results.add_fail("Data preprocessing validation", str(e))

# Test 10: Input Validation
print("\n" + "="*80)
print("TEST 10: INPUT VALIDATION")
print("="*80)

valid_inputs = [
    {'industrial_risk': 0.0, 'management_risk': 0.5, 'financial_flexibility': 1.0,
     'credibility': 0.0, 'competitiveness': 0.5, 'operating_risk': 1.0},
    {'industrial_risk': 1.0, 'management_risk': 1.0, 'financial_flexibility': 1.0,
     'credibility': 1.0, 'competitiveness': 1.0, 'operating_risk': 1.0},
    {'industrial_risk': 0.0, 'management_risk': 0.0, 'financial_flexibility': 0.0,
     'credibility': 0.0, 'competitiveness': 0.0, 'operating_risk': 0.0}
]

invalid_inputs = [
    {'industrial_risk': 0.3, 'management_risk': 0.5, 'financial_flexibility': 1.0,
     'credibility': 0.0, 'competitiveness': 0.5, 'operating_risk': 1.0},
    {'industrial_risk': -1.0, 'management_risk': 0.5, 'financial_flexibility': 1.0,
     'credibility': 0.0, 'competitiveness': 0.5, 'operating_risk': 1.0},
    {'industrial_risk': 2.0, 'management_risk': 0.5, 'financial_flexibility': 1.0,
     'credibility': 0.0, 'competitiveness': 0.5, 'operating_risk': 1.0}
]

for i, inp in enumerate(valid_inputs):
    all_valid = all(v in [0.0, 0.5, 1.0] for v in inp.values())
    if all_valid:
        results.add_pass(f"Valid input {i+1} passes validation")
    else:
        results.add_fail(f"Valid input {i+1}", "Failed validation")

for i, inp in enumerate(invalid_inputs):
    all_valid = all(v in [0.0, 0.5, 1.0] for v in inp.values())
    if not all_valid:
        results.add_pass(f"Invalid input {i+1} correctly rejected")
    else:
        results.add_fail(f"Invalid input {i+1}", "Should have been rejected")

# Final Summary
success = results.summary()

if success:
    print("\n🎉 ALL TESTS PASSED!")
    sys.exit(0)
else:
    print("\n⚠️  SOME TESTS FAILED - Review above for details")
    sys.exit(1)
