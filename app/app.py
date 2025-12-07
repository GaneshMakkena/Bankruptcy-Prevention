import streamlit as st
import joblib
import pandas as pd
import logging
from datetime import datetime
import os

# Configure logging
log_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')
os.makedirs(log_dir, exist_ok=True)
logging.basicConfig(
    filename=os.path.join(log_dir, 'app.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Load model with error handling
@st.cache_resource
def load_model():
    try:
        model_paths = [
            os.path.join(os.path.dirname(__file__), '..', 'model', 'bankruptcy_model_v3.pkl'),
            os.path.join(os.path.dirname(__file__), '..', 'model', 'bankruptcy_model_v2.pkl'),
            os.path.join(os.path.dirname(__file__), '..', 'model', 'bankruptcy_model.pkl')
        ]
        
        model_path = None
        for path in model_paths:
            if os.path.exists(path):
                model_path = path
                break
        
        if model_path is None:
            raise FileNotFoundError("No model file found in model directory")
        
        features_path = os.path.join(os.path.dirname(__file__), '..', 'model', 'feature_names.pkl')
        metadata_path = os.path.join(os.path.dirname(__file__), '..', 'model', 'model_metadata_v3.pkl')
        
        loaded_model = joblib.load(model_path)
        loaded_features = joblib.load(features_path)
        
        loaded_metadata = None
        if os.path.exists(metadata_path):
            loaded_metadata = joblib.load(metadata_path)
        
        logging.info("Model loaded successfully from %s", model_path)
        return loaded_model, loaded_features, loaded_metadata
    except FileNotFoundError as e:
        logging.error("Model loading failed: %s", e)
        st.error(f"Model file not found: {e}")
        return None, None, None
    except Exception as e:
        logging.error("Model loading failed: %s", e)
        st.error(f"Failed to load model: {e}")
        return None, None, None


def main():
    """Main function to run the Streamlit application."""
    
    # Page config - must be first Streamlit command
    st.set_page_config(
        page_title="Bankruptcy Risk Predictor", 
        page_icon="📊", 
        layout="centered",
        initial_sidebar_state="collapsed"
    )
    
    # Minimal CSS
    st.markdown("""
    <style>
        .block-container {padding-top: 2rem; padding-bottom: 2rem; max-width: 800px;}
        h1 {font-weight: 600; letter-spacing: -0.02em;}
        .stMetric {background: #f8f9fa; padding: 1rem; border-radius: 8px;}
        .risk-high {background: linear-gradient(135deg, #fee2e2, #fecaca); padding: 1.5rem; border-radius: 12px; border-left: 4px solid #ef4444;}
        .risk-low {background: linear-gradient(135deg, #dcfce7, #bbf7d0); padding: 1.5rem; border-radius: 12px; border-left: 4px solid #22c55e;}
        div[data-testid="stForm"] {background: #fafafa; padding: 1.5rem; border-radius: 12px; border: 1px solid #e5e7eb;}
    </style>
    """, unsafe_allow_html=True)
    
    model, features, metadata = load_model()

    if model is None:
        st.error("Failed to load the model. Please check the logs.")
        return

    # Header
    st.title("Bankruptcy Risk Predictor")
    st.caption("AI-powered financial risk assessment for businesses")
    
    # Risk factor inputs
    st.markdown("### Risk Factors")
    
    feature_labels = {
        "industrial_risk": "Industrial Risk",
        "management_risk": "Management Risk", 
        "financial_flexibility": "Financial Flexibility",
        "credibility": "Credibility",
        "competitiveness": "Competitiveness",
        "operating_risk": "Operating Risk"
    }
    
    risk_options = ["Low", "Medium", "High"]
    risk_values = {"Low": 0.0, "Medium": 0.5, "High": 1.0}
    
    inputs = {}
    
    # Two columns for inputs
    col1, col2 = st.columns(2)
    
    feature_keys = list(feature_labels.keys())
    for i, key in enumerate(feature_keys):
        with col1 if i < 3 else col2:
            selection = st.selectbox(
                feature_labels[key],
                risk_options,
                key=key,
                index=0
            )
            inputs[key] = risk_values[selection]
    
    st.markdown("")
    
    # Quick test buttons
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
    with col_btn1:
        if st.button("Test High Risk", type="secondary"):
            for key in inputs:
                st.session_state[key] = "High"
            st.rerun()
    with col_btn2:
        if st.button("Test Low Risk", type="secondary"):
            for key in inputs:
                st.session_state[key] = "Low"
            st.rerun()
    
    st.markdown("")
    
    # Predict button
    if st.button("Analyze Risk", type="primary", use_container_width=True):
        try:
            input_df = pd.DataFrame([inputs])
            prediction = model.predict(input_df)[0]
            probability = model.predict_proba(input_df)[0]
            
            logging.info("Prediction - Inputs: %s, Result: %s, Prob: %.4f", inputs, prediction, probability[1])
            
            st.markdown("---")
            st.markdown("### Results")
            
            # Key metrics
            m1, m2, m3 = st.columns(3)
            
            with m1:
                result = "At Risk" if prediction == 1 else "Stable"
                st.metric("Status", result)
            
            with m2:
                st.metric("Risk Probability", f"{probability[1]:.0%}")
            
            with m3:
                confidence = max(probability) * 100
                st.metric("Confidence", f"{confidence:.0f}%")
            
            st.markdown("")
            
            # Risk alert
            if prediction == 1:
                st.markdown("""
                <div class="risk-high">
                    <strong>High Risk Detected</strong><br>
                    <span style="color: #7f1d1d; font-size: 0.9rem;">
                        Consider reviewing operational costs, securing additional funding, and consulting financial advisors.
                    </span>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="risk-low">
                    <strong>Low Risk - Stable</strong><br>
                    <span style="color: #14532d; font-size: 0.9rem;">
                        Continue monitoring risk indicators and maintain current financial practices.
                    </span>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("")
            
            # Simple probability bar
            st.caption("Risk Level")
            st.progress(float(probability[1]))
            
            # Collapsible details
            with st.expander("View Details"):
                # Input summary
                st.markdown("**Input Summary**")
                summary_data = []
                for k, v in inputs.items():
                    level = "High" if v == 1.0 else "Medium" if v == 0.5 else "Low"
                    summary_data.append({
                        'Factor': feature_labels[k],
                        'Level': level
                    })
                st.dataframe(pd.DataFrame(summary_data), use_container_width=True, hide_index=True)
                
                # Download report
                st.markdown("")
                report = f"""BANKRUPTCY RISK ASSESSMENT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Status: {"At Risk" if prediction == 1 else "Stable"}
Risk Probability: {probability[1]:.1%}
Confidence: {confidence:.1f}%

Risk Factors:
{chr(10).join([f"- {feature_labels[k]}: {'High' if v == 1.0 else 'Medium' if v == 0.5 else 'Low'}" for k, v in inputs.items()])}

Note: For critical decisions, consult financial professionals.
"""
                st.download_button(
                    "Download Report",
                    data=report,
                    file_name=f"risk_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
                
        except Exception as e:
            st.error(f"Prediction failed: {e}")
            logging.error("Prediction error: %s", str(e))
    
    # Footer
    st.markdown("---")
    st.caption("For informational purposes only. Consult financial professionals for critical decisions.")


if __name__ == '__main__':
    main()
