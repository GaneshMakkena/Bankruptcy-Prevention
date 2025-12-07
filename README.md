# 🏦 Bankruptcy Prevention System

An AI-powered bankruptcy risk prediction platform built with machine learning and Streamlit. This application helps businesses assess their bankruptcy risk by analyzing key financial and operational risk factors.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3.0-orange.svg)
![XGBoost](https://img.shields.io/badge/XGBoost-1.7.6-green.svg)

---

## ✨ Features

- **Real-time Risk Assessment**: Instantly predict bankruptcy risk based on 6 key business factors
- **Probability Scores**: Get detailed probability percentages for risk assessment
- **Interactive UI**: Modern, clean Streamlit interface with intuitive controls
- **Downloadable Reports**: Generate and download risk assessment reports
- **Comprehensive Logging**: Track all predictions for audit and analysis
- **Robust Testing**: Full test suite for model validation and quality assurance

---

## 🎯 Risk Factors Analyzed

| Factor | Description |
|--------|-------------|
| **Industrial Risk** | Risk associated with the industry sector |
| **Management Risk** | Quality and stability of management practices |
| **Financial Flexibility** | Ability to adapt to changing financial conditions |
| **Credibility** | Business reputation and trustworthiness |
| **Competitiveness** | Market position relative to competitors |
| **Operating Risk** | Day-to-day operational risk factors |

Each factor accepts three risk levels: **Low (0)**, **Medium (0.5)**, or **High (1)**

---

## 📁 Project Structure

```
Bankruptcy Prevention/
├── app/
│   └── app.py              # Main Streamlit application
├── model/
│   ├── bankruptcy_model_v3.pkl    # Trained ML model (XGBoost)
│   ├── feature_names.pkl          # Feature configuration
│   └── model_metadata_v3.pkl      # Model metadata
├── data/
│   └── Bankruptcy (2).xlsx        # Training dataset
├── notebooks/
│   ├── Bank-Model.ipynb           # Model development notebook
│   ├── Bankruptcy-Prevention.ipynb # Analysis notebook
│   └── requirements.txt           # Notebook dependencies
├── tests/
│   ├── test_basic.py              # Basic project tests
│   ├── test_pipeline.py           # Pipeline unit tests
│   └── test_suite.py              # Comprehensive test suite
├── utils/
│   └── preprocessing.py           # Data preprocessing utilities
├── logs/                          # Application logs
├── run_app.sh                     # Application launcher script
├── .gitignore                     # Git ignore configuration
└── README.md                      # This file
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/bankruptcy-prevention.git
   cd bankruptcy-prevention
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r notebooks/requirements.txt
   ```

### Running the Application

**Option 1: Using the launcher script**
```bash
./run_app.sh
```

**Option 2: Direct Streamlit command**
```bash
streamlit run app/app.py
```

The application will open in your browser at `http://localhost:8501`

---

## 💻 Usage

1. **Launch the application** using one of the methods above
2. **Set risk levels** for each of the 6 business factors using the dropdown menus
3. **Click "Analyze Risk"** to get your prediction
4. **View results** including:
   - Risk status (At Risk / Stable)
   - Risk probability percentage
   - Confidence score
5. **Download report** (optional) for record-keeping

### Quick Test Buttons
- **Test High Risk**: Sets all factors to "High" for testing
- **Test Low Risk**: Sets all factors to "Low" for testing

---

## 🧪 Testing

Run the test suite to validate the installation:

```bash
# Run all tests with pytest
pytest tests/ -v

# Run specific test files
pytest tests/test_pipeline.py -v
pytest tests/test_basic.py -v

# Run basic tests without pytest
python tests/test_basic.py
```

---

## 🔧 Technology Stack

| Component | Technology |
|-----------|------------|
| **Frontend** | Streamlit |
| **ML Framework** | scikit-learn, XGBoost |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **Model Interpretation** | SHAP |
| **Testing** | pytest |

---

## 📊 Model Information

- **Algorithm**: XGBoost Classifier
- **Features**: 6 risk factors (scaled 0-1)
- **Output**: Binary classification (Bankruptcy Risk: Yes/No)
- **Probability**: Continuous score (0-100%)

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

---

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

*Disclaimer: This tool is for informational purposes only. Always consult financial professionals for critical business decisions.*
