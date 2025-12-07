"""
Basic Test Suite - No External Dependencies
Tests project structure and file integrity
"""
import os
import sys
from pathlib import Path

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
base_path = Path(__file__).parent.parent

print("="*80)
print("BANKRUPTCY PREVENTION SYSTEM - BASIC TEST SUITE")
print("="*80)

# Test 1: Project Structure
print("\n" + "="*80)
print("TEST 1: PROJECT STRUCTURE")
print("="*80)

required_dirs = ['app', 'data', 'model', 'notebooks', 'tests']
for dir_name in required_dirs:
    dir_path = base_path / dir_name
    if dir_path.exists() and dir_path.is_dir():
        results.add_pass(f"Directory exists: {dir_name}/")
    else:
        results.add_fail(f"Directory exists: {dir_name}/", "Not found")

# Test 2: Critical Files
print("\n" + "="*80)
print("TEST 2: CRITICAL FILES")
print("="*80)

critical_files = {
    'app/app.py': 'Main application',
    'data/Bankruptcy (2).xlsx': 'Dataset',
    'notebooks/Bankruptcy-Prevention.ipynb': 'Training notebook',
    'README.md': 'Project documentation'
}

for file_path, description in critical_files.items():
    full_path = base_path / file_path
    if full_path.exists() and full_path.is_file():
        size = full_path.stat().st_size
        results.add_pass(f"{description}: {file_path} ({size} bytes)")
    else:
        results.add_fail(f"{description}: {file_path}", "Not found")

# Test 3: Model Files
print("\n" + "="*80)
print("TEST 3: MODEL FILES")
print("="*80)

model_files = [
    'model/bankruptcy_model_v3.pkl',
    'model/feature_names.pkl',
    'model/model_metadata_v3.pkl'
]

for model_file in model_files:
    model_path = base_path / model_file
    if model_path.exists():
        size = model_path.stat().st_size
        results.add_pass(f"Model file: {model_file} ({size} bytes)")
    else:
        results.add_fail(f"Model file: {model_file}", "Not found")

# Test 4: Documentation Files
print("\n" + "="*80)
print("TEST 4: DOCUMENTATION")
print("="*80)

doc_files = {
    'README.md': ['Overview', 'Features', 'Installation', 'Usage'],
    'TECHNICAL_DOCUMENTATION.md': ['Architecture', 'Model', 'API'],
    'USER_GUIDE.md': ['Getting Started', 'Risk Factors', 'How to Use']
}

for doc_file, keywords in doc_files.items():
    doc_path = base_path / doc_file
    if doc_path.exists():
        try:
            with open(doc_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            size = len(content)
            results.add_pass(f"Documentation: {doc_file} ({size} chars)")
            
            # Check for key sections
            found_keywords = sum(1 for kw in keywords if kw.lower() in content.lower())
            if found_keywords >= len(keywords) // 2:
                results.add_pass(f"  Content check: {found_keywords}/{len(keywords)} sections found")
            else:
                results.add_warning(f"  Content check: {doc_file}", 
                                  f"Only {found_keywords}/{len(keywords)} sections found")
        except Exception as e:
            results.add_fail(f"Reading {doc_file}", str(e))
    else:
        results.add_fail(f"Documentation: {doc_file}", "Not found")

# Test 5: Application Code Quality
print("\n" + "="*80)
print("TEST 5: APPLICATION CODE QUALITY")
print("="*80)

try:
    app_path = base_path / 'app' / 'app.py'
    with open(app_path, 'r', encoding='utf-8') as f:
        app_code = f.read()
    
    results.add_pass(f"App code readable ({len(app_code)} chars)")
    
    # Check imports
    required_imports = ['streamlit', 'joblib', 'pandas', 'logging', 'datetime']
    for imp in required_imports:
        if f"import {imp}" in app_code:
            results.add_pass(f"  Import: {imp}")
        else:
            results.add_warning(f"  Import: {imp}", "Not found")
    
    # Check functions
    if 'def load_model()' in app_code:
        results.add_pass("  Function: load_model()")
    else:
        results.add_fail("  Function: load_model()", "Not found")
    
    # Check error handling
    try_count = app_code.count('try:')
    except_count = app_code.count('except')
    if try_count > 0 and except_count > 0:
        results.add_pass(f"  Error handling: {try_count} try blocks, {except_count} except blocks")
    else:
        results.add_warning("  Error handling", "Limited or no error handling")
    
    # Check logging
    if 'logging.basicConfig' in app_code and 'logging.info' in app_code:
        results.add_pass("  Logging: Configured and used")
    else:
        results.add_warning("  Logging", "May not be fully configured")
    
    # Check Streamlit usage
    st_components = ['st.sidebar', 'st.button', 'st.metric', 'st.error', 'st.success']
    found_components = [comp for comp in st_components if comp in app_code]
    results.add_pass(f"  Streamlit components: {len(found_components)}/{len(st_components)} found")
    
except Exception as e:
    results.add_fail("App code analysis", str(e))

# Test 6: Logs Directory
print("\n" + "="*80)
print("TEST 6: LOGS DIRECTORY")
print("="*80)

logs_dir = base_path / 'logs'
if logs_dir.exists():
    results.add_pass("Logs directory exists")
    
    # Check if writable
    test_file = logs_dir / '.test_write'
    try:
        test_file.touch()
        test_file.unlink()
        results.add_pass("Logs directory is writable")
    except Exception as e:
        results.add_fail("Logs directory writable", str(e))
else:
    results.add_warning("Logs directory", "Does not exist (will be created on first run)")

# Test 7: File Sizes Validation
print("\n" + "="*80)
print("TEST 7: FILE SIZE VALIDATION")
print("="*80)

size_checks = {
    'data/Bankruptcy (2).xlsx': (5000, 100000, 'Dataset'),
    'app/app.py': (5000, 50000, 'Application'),
    'README.md': (1000, 20000, 'README'),
    'TECHNICAL_DOCUMENTATION.md': (3000, 50000, 'Technical docs'),
    'USER_GUIDE.md': (5000, 100000, 'User guide')
}

for file_path, (min_size, max_size, description) in size_checks.items():
    full_path = base_path / file_path
    if full_path.exists():
        size = full_path.stat().st_size
        if min_size <= size <= max_size:
            results.add_pass(f"{description} size OK: {size} bytes")
        elif size < min_size:
            results.add_warning(f"{description} size", f"Smaller than expected: {size} bytes")
        else:
            results.add_warning(f"{description} size", f"Larger than expected: {size} bytes")
    else:
        results.add_fail(f"{description} size check", "File not found")

# Test 8: Code Syntax Check
print("\n" + "="*80)
print("TEST 8: PYTHON SYNTAX VALIDATION")
print("="*80)

python_files = ['app/app.py', 'tests/test_suite.py', 'tests/test_basic.py']
for py_file in python_files:
    py_path = base_path / py_file
    if py_path.exists():
        try:
            with open(py_path, 'r', encoding='utf-8') as f:
                code = f.read()
            compile(code, py_file, 'exec')
            results.add_pass(f"Syntax valid: {py_file}")
        except SyntaxError as e:
            results.add_fail(f"Syntax check: {py_file}", f"Line {e.lineno}: {e.msg}")
        except Exception as e:
            results.add_warning(f"Syntax check: {py_file}", str(e))
    else:
        results.add_warning(f"Syntax check: {py_file}", "File not found")

# Test 9: README Content Validation
print("\n" + "="*80)
print("TEST 9: README CONTENT VALIDATION")
print("="*80)

readme_path = base_path / 'README.md'
if readme_path.exists():
    with open(readme_path, 'r', encoding='utf-8') as f:
        readme = f.read()
    
    required_sections = [
        'Overview', 'Features', 'Risk Factors', 'Installation', 
        'Usage', 'Model Performance', 'Technologies'
    ]
    
    for section in required_sections:
        if section.lower() in readme.lower():
            results.add_pass(f"  README section: {section}")
        else:
            results.add_warning(f"  README section: {section}", "Not found")
    
    # Check for code blocks
    if '```' in readme:
        results.add_pass("  Code examples present")
    else:
        results.add_warning("  Code examples", "No code blocks found")

# Test 10: Project Completeness
print("\n" + "="*80)
print("TEST 10: PROJECT COMPLETENESS")
print("="*80)

completeness_checks = {
    'Data pipeline': base_path / 'notebooks' / 'Bankruptcy-Prevention.ipynb',
    'Web application': base_path / 'app' / 'app.py',
    'Trained model': base_path / 'model' / 'bankruptcy_model_v3.pkl',
    'Documentation': base_path / 'README.md',
    'Test suite': base_path / 'tests' / 'test_suite.py'
}

for component, path in completeness_checks.items():
    if path.exists():
        results.add_pass(f"Component present: {component}")
    else:
        results.add_fail(f"Component missing: {component}", "Not found")

# Final Summary
print("\n" + "="*80)
print("DETAILED PROJECT ANALYSIS")
print("="*80)

# Count files by type
all_files = list(base_path.rglob('*'))
file_types = {}
for f in all_files:
    if f.is_file():
        ext = f.suffix or 'no_extension'
        file_types[ext] = file_types.get(ext, 0) + 1

print("\nFile Distribution:")
for ext, count in sorted(file_types.items(), key=lambda x: x[1], reverse=True):
    print(f"  {ext}: {count} files")

print(f"\nTotal files: {sum(file_types.values())}")
print(f"Total directories: {sum(1 for f in all_files if f.is_dir())}")

# Calculate total project size
total_size = sum(f.stat().st_size for f in all_files if f.is_file())
print(f"Total project size: {total_size:,} bytes ({total_size/1024/1024:.2f} MB)")

success = results.summary()

if success:
    print("\n🎉 ALL BASIC TESTS PASSED!")
    print("✅ Project structure is valid and complete")
    sys.exit(0)
else:
    print("\n⚠️  SOME TESTS FAILED")
    print("Review the failures above and fix issues")
    sys.exit(1)
