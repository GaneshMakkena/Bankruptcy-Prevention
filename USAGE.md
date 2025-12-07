# 📖 User Guide

A comprehensive guide to using the Bankruptcy Prevention System.

---

## Overview

The Bankruptcy Prevention System is an AI-powered tool that predicts bankruptcy risk for businesses based on six key risk factors. It provides real-time analysis with probability scores and actionable insights.

---

## Getting Started

### Launching the Application

1. Open a terminal in the project directory
2. Run the application:
   ```bash
   ./run_app.sh
   # OR
   streamlit run app/app.py
   ```
3. Your browser will open to `http://localhost:8501`

---

## Understanding Risk Factors

### The Six Risk Indicators

| Factor | What It Measures | Low Risk | High Risk |
|--------|------------------|----------|-----------|
| **Industrial Risk** | Sector volatility and market conditions | Stable industry | Volatile industry |
| **Management Risk** | Leadership quality and decision-making | Strong management | Weak management |
| **Financial Flexibility** | Ability to adapt financially | High flexibility | Limited flexibility |
| **Credibility** | Business reputation | Good reputation | Poor reputation |
| **Competitiveness** | Market position | Strong position | Weak position |
| **Operating Risk** | Operational stability | Stable operations | Unstable operations |

### Risk Levels

- **Low (0)**: Minimal risk in this area
- **Medium (0.5)**: Moderate risk requiring attention
- **High (1)**: Significant risk requiring immediate action

---

## Making a Prediction

### Step 1: Enter Risk Factors

Use the dropdown menus to select the risk level for each factor:

1. **Industrial Risk** - Assess your industry's current state
2. **Management Risk** - Evaluate management quality
3. **Financial Flexibility** - Consider your financial adaptability
4. **Credibility** - Rate your business reputation
5. **Competitiveness** - Assess market position
6. **Operating Risk** - Evaluate operational stability

### Step 2: Analyze Risk

Click the **"Analyze Risk"** button (blue) to run the prediction.

### Step 3: Review Results

The system displays:

| Metric | Description |
|--------|-------------|
| **Status** | "At Risk" or "Stable" |
| **Risk Probability** | Percentage chance of bankruptcy |
| **Confidence** | Model confidence in the prediction |

---

## Interpreting Results

### Risk Status

- **🟢 Stable / Low Risk**: Continue monitoring; maintain current practices
- **🔴 At Risk / High Risk**: Take immediate action; consult financial advisors

### Probability Score

| Range | Interpretation |
|-------|----------------|
| 0-20% | Very low risk |
| 20-40% | Low risk |
| 40-60% | Moderate risk |
| 60-80% | High risk |
| 80-100% | Very high risk |

### Confidence Score

Higher confidence (>80%) indicates the model is more certain about its prediction.

---

## Quick Testing

Use the built-in test buttons:

- **Test High Risk**: Sets all factors to "High" - should predict bankruptcy risk
- **Test Low Risk**: Sets all factors to "Low" - should predict stable

These buttons help verify the system is working correctly.

---

## Downloading Reports

1. After making a prediction, click **"View Details"**
2. Click **"Download Report"**
3. A text file will be saved containing:
   - Prediction timestamp
   - Risk status and probability
   - All input factor values
   - Recommendations

---

## Best Practices

### For Accurate Predictions

1. **Be honest** - Enter realistic risk assessments
2. **Update regularly** - Reassess as conditions change
3. **Consider trends** - Think about direction of each factor
4. **Consult experts** - Use in conjunction with professional advice

### Using Results

| If Prediction Is | Recommended Actions |
|------------------|---------------------|
| **Low Risk** | Continue monitoring quarterly |
| **Medium Risk** | Review financials monthly; identify improvement areas |
| **High Risk** | Immediately consult financial advisors; develop action plan |

---

## Limitations

> ⚠️ **Important Disclaimer**

- This tool is for **informational purposes only**
- It should **not replace** professional financial advice
- Model accuracy depends on honest input data
- Past patterns don't guarantee future results

---

## Frequently Asked Questions

**Q: How accurate is the model?**  
A: The model was trained on historical data and provides probability-based predictions. Always use it as one input among many for decision-making.

**Q: Can I use this for any industry?**  
A: Yes, the model uses general business risk factors applicable across industries.

**Q: How often should I run assessments?**  
A: Quarterly reviews are recommended, or whenever significant business changes occur.

**Q: Is my data saved?**  
A: Predictions are logged locally for your records. No data is sent externally.

---

## Getting Help

- Check the [README.md](README.md) for technical setup
- Review [INSTALLATION.md](INSTALLATION.md) for setup issues
- Open a GitHub issue for bugs or feature requests
