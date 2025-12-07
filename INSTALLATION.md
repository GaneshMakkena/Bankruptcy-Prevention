# 📦 Installation Guide

This guide provides detailed instructions for setting up the Bankruptcy Prevention System on your local machine.

---

## System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| **Python** | 3.9+ | 3.11+ |
| **RAM** | 4 GB | 8 GB |
| **Disk Space** | 500 MB | 1 GB |
| **OS** | macOS, Linux, Windows | macOS, Linux |

---

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/bankruptcy-prevention.git
cd bankruptcy-prevention
```

Or download the ZIP file and extract it.

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv env
source env/bin/activate
```

**Windows:**
```bash
python -m venv env
env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r notebooks/requirements.txt
```

### 4. Verify Installation

```bash
# Check if Streamlit is installed
streamlit --version

# Run the test suite
pytest tests/ -v
```

---

## Dependencies

The application requires the following Python packages:

| Package | Version | Purpose |
|---------|---------|---------|
| `pandas` | 2.0.3 | Data manipulation |
| `numpy` | 1.24.3 | Numerical computing |
| `scikit-learn` | 1.3.0 | Machine learning |
| `xgboost` | 1.7.6 | Gradient boosting model |
| `imbalanced-learn` | 0.11.0 | Handling imbalanced data |
| `matplotlib` | 3.7.2 | Visualization |
| `seaborn` | 0.12.2 | Statistical visualization |
| `shap` | 0.42.1 | Model interpretation |
| `streamlit` | 1.28.0 | Web application framework |
| `joblib` | 1.3.2 | Model serialization |
| `openpyxl` | 3.1.2 | Excel file handling |

---

## Running the Application

### Quick Start

```bash
./run_app.sh
```

### Manual Start

```bash
streamlit run app/app.py
```

### With Custom Port

```bash
streamlit run app/app.py --server.port 8080
```

---

## Troubleshooting

### Common Issues

**1. Module Not Found Error**
```bash
pip install -r notebooks/requirements.txt
```

**2. Permission Denied (run_app.sh)**
```bash
chmod +x run_app.sh
```

**3. Port Already in Use**
```bash
streamlit run app/app.py --server.port 8502
```

**4. Model File Not Found**
Ensure you're running from the project root directory and the `model/` folder contains the `.pkl` files.

---

## Development Setup

For development, install additional tools:

```bash
pip install pytest pytest-cov black flake8
```

### Run Tests
```bash
pytest tests/ -v --cov=app --cov=utils
```

### Code Formatting
```bash
black app/ utils/ tests/
```

---

## Updating

To update to the latest version:

```bash
git pull origin main
pip install -r notebooks/requirements.txt --upgrade
```

---

## Uninstallation

```bash
# Deactivate virtual environment
deactivate

# Remove project directory
cd ..
rm -rf bankruptcy-prevention
```
