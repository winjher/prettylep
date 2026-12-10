import os
import datetime
from io import BytesIO

import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf
import plotly.express as px
from PIL import Image

# --- Project data modules ---
from Data.butterfly_species_info import (
    BUTTERFLY_SPECIES_INFO,
    LIFESTAGES_INFO,
    PUPAE_DEFECTS_INFO,
    LARVAL_DISEASES_INFO,
    LARVAL_STAGES_INFO,
)

# Optional: only exists if you add it to your data file
try:
    from Data.butterfly_species_info import LARVAL_STAGES_INFO
except ImportError:
    LARVAL_STAGES_INFO = {}

# Re-exported so `from modules.ai_classification import load_from_csv` still works
from utils.csv_handlers import load_from_csv  # noqa: F401

# --- Configuration Constants ---
MODEL_DIR = './model'
IMAGE_SIZE = (180, 180)
CLASSIFICATION_CSV = 'ai_classifications.csv'


# --- Model Loading with Caching ---
@st.cache_resource
def load_model(model_name):
    """Load a TensorFlow model and cache it to prevent re-loading."""
    model_path = os.path.join(MODEL_DIR, model_name)
    if not os.path.exists(model_path):
        st.warning(f"Model not found at: {model_path}")
        return None
    try:
        return tf.keras.models.load_model(model_path)
    except Exception as e:
        st.error(f"Error loading {model_name}: {e}")
        return None


# --- Main Application Class ---
class ButterflyApp:
    def __init__(self):
        # NOTE: st.set_page_config() is NOT called here. Call it once in app.py,
        # as the very first Streamlit command, or it will crash.
        self._initialize_session_state()
        self._check_model_directory()
        self._models = self._load_all_models()
        self._class_info = self._get_class_info()

    # ------------------------------------------------------------------ setup
    def _initialize_session_state(self):
        defaults = {
            'image': None,
            'analysis_type': "Complete Analysis (All Models)",
            'analysis_results': None,
            'username': "Guest User",
        }
        for key, value in defaults.items():
            if key not in st.session_state:
                st.session_state[key] = value

    def _check_model_directory(self):
        if not os.path.exists(MODEL_DIR):
            st.error(f"Model directory not found: {MODEL_DIR}")
            st.info("Please create the directory and place your trained models inside.")
            st.stop()

    def _load_all_models(self):
        return {
            'butterfly_species_model': load_model('model_Butterfly_Species.h5'),
            'lifestages_model': load_model('model_Life_Stages.h5'),
            'pupaedefects_model': load_model('model_Pupae_Defects.h5'),
            'larvaldiseases_model': load_model('model_Larval_Diseases.h5'),
            'larvalstages_model': load_model('model_Larval_Stages.h5'),
        }

    def _get_class_info(self):
        # NOTE: the order of these keys must match the class order used in training.
        return {
            'butterfly_species_info': BUTTERFLY_SPECIES_INFO,
            'butterfly_species_names': list(BUTTERFLY_SPECIES_INFO.keys()),
            'lifestages_info': LIFESTAGES_INFO,
            'lifestages_names': list(LIFESTAGES_INFO.keys()),
            'pupaedefects_info': PUPAE_DEFECTS_INFO,
            'pupaedefects_names': list(PUPAE_DEFECTS_INFO.keys()),
            'larvaldiseases_info': LARVAL_DISEASES_INFO,
            'larvaldiseases_names': list(LARVAL_DISEASES_INFO.keys()),
            'larvalstages_info': LARVAL_STAGES_INFO,
            'larvalstages_names': list(LARVAL_STAGES_INFO.keys()),
        }

    # -------------------------------------------------------------------- run
    def run(self):
        st.title("🤖 AI Butterfly Classification System")
        st.caption("CNN-powered analysis for species identification, lifecycle stages, and health assessment")

        self._display_main_ui()

        st.markdown("---")
        self._display_info_sections()

    def _display_main_ui(self):
        st.session_state.analysis_type = st.selectbox("Analysis Type", [
            "Complete Analysis (All Models)", "Species Identification", "Lifecycle Stage",
            "Larval Disease Detection", "Pupae Defect Analysis", "Larval Stages",
        ])

        upload_option = st.radio("Image Source", ["Upload File", "Camera Capture"])

        if upload_option == "Upload File":
            uploaded_file = st.file_uploader(
                "Upload Butterfly Image", type=["jpg", "jpeg", "png"],
                help="Upload a clear image of the butterfly/larva/pupa for analysis",
            )
            if uploaded_file:
                st.session_state.image = Image.open(uploaded_file).convert("RGB")
        else:
            camera_image = st.camera_input("Take a photo")
            if camera_image:
                st.session_state.image = Image.open(camera_image).convert("RGB")

        if st.session_state.image is not None:
            self._display_image_and_analysis_button()

    def _display_image_and_analysis_button(self):
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(st.session_state.image, caption="Uploaded Image")

        with col2:
            st.write("**Image Information:**")
            st.write(f"Size: {st.session_state.image.size}")
            st.write(f"Mode: {st.session_state.image.mode}")

            if st.button("🔍 Analyze Image", type="primary"):
                self._handle_analysis()

        if st.session_state.analysis_results:
            self._display_results(st.session_state.analysis_results)

    def _handle_analysis(self):
        with st.spinner("Processing image with AI models..."):
            results = self._perform_classification()
            st.session_state.analysis_results = results

            if "error" not in results:
                self._save_analysis_results(results)

    # --------------------------------------------------------- classification
    def _perform_classification(self):
        results = {}

        try:
            img_buffer = BytesIO()
            st.session_state.image.save(img_buffer, format='PNG')

            analysis_type = st.session_state.analysis_type
            ci = self._class_info
            models = self._models
            run_all = analysis_type == "Complete Analysis (All Models)"

            if run_all or analysis_type == "Species Identification":
                img_buffer.seek(0)
                r = self._classify_image(
                    img_buffer, models['butterfly_species_model'],
                    ci['butterfly_species_names'], ci['butterfly_species_info'],
                )
                if r:
                    results["species"] = {
                        "predicted_class": r['class_name'],
                        "confidence": r['score'] / 100,
                        "top_3": [{"class": p['class_name'], "confidence": p['score'] / 100}
                                  for p in r['top_predictions']],
                        "details": r,
                    }

            if run_all or analysis_type == "Lifecycle Stage":
                img_buffer.seek(0)
                r = self._classify_image(
                    img_buffer, models['lifestages_model'],
                    ci['lifestages_names'], ci['lifestages_info'],
                )
                if r:
                    results["lifecycle"] = {
                        "predicted_class": r['class_name'],
                        "confidence": r['score'] / 100,
                        "description": r.get('stages_info', 'No description available'),
                        "details": r,
                    }

            if run_all or analysis_type == "Larval Disease Detection":
                img_buffer.seek(0)
                r = self._classify_image(
                    img_buffer, models['larvaldiseases_model'],
                    ci['larvaldiseases_names'], ci['larvaldiseases_info'],
                )
                if r:
                    results["diseases"] = {
                        "predicted_class": r['class_name'],
                        "confidence": r['score'] / 100,
                        "treatment": r.get('treatment_info', 'No treatment information available'),
                        "details": r,
                    }

            if run_all or analysis_type == "Pupae Defect Analysis":
                img_buffer.seek(0)
                r = self._classify_image(
                    img_buffer, models['pupaedefects_model'],
                    ci['pupaedefects_names'], ci['pupaedefects_info'],
                )
                if r:
                    results["defects"] = {
                        "predicted_class": r['class_name'],
                        "confidence": r['score'] / 100,
                        "quality_info": r.get('quality_info', 'No quality information available'),
                        "details": r,
                    }

            if run_all or analysis_type == "Larval Stages":
                img_buffer.seek(0)
                r = self._classify_image(
                    img_buffer, models['larvalstages_model'],
                    ci['larvalstages_names'], ci['larvalstages_info'],
                )
                if r:
                    results["larval_stages"] = {
                        "predicted_class": r['class_name'],
                        "confidence": r['score'] / 100,
                        "description": r.get('stages_info', 'No description available'),
                        "details": r,
                    }

            if not results:
                results["error"] = "No model produced a result. Check that the model files exist in ./model."

        except Exception as e:
            st.error(f"Classification error: {e}")
            results["error"] = str(e)

        return results

    def _classify_image(self, image_file, model, class_names, details_dict=None):
        """Classify an image using a specific TensorFlow model."""
        if model is None or not class_names:
            return None

        try:
            image = Image.open(image_file).convert("RGB")
            img_resized = image.resize(IMAGE_SIZE)
            img_array = tf.keras.utils.img_to_array(img_resized)
            img_array = tf.expand_dims(img_array, 0)

            predictions = model.predict(img_array, verbose=0)
            result = tf.nn.softmax(predictions[0]).numpy()

            top_indices = np.argsort(result)[::-1][:3]
            top_predictions = []
            for i in top_indices:
                if i < len(class_names):
                    top_predictions.append({
                        "class_name": class_names[i],
                        "score": float(result[i]) * 100,
                    })

            idx = int(np.argmax(result))
            score = float(np.max(result)) * 100

            if idx < len(class_names):
                name = class_names[idx]
                result_data = {
                    "class_name": name,
                    "score": score,
                    "index": idx,
                    "top_predictions": top_predictions,
                    "model_details": details_dict,
                }
                if details_dict and name in details_dict:
                    result_data.update(details_dict[name])
                return result_data

            return {"class_name": "Unknown Class", "score": 0.0, "index": idx, "top_predictions": []}

        except Exception as e:
            st.error(f"Error during image classification: {e}")
            return None

    # ---------------------------------------------------------------- display
    def _display_results(self, results):
        st.subheader("🔬 Analysis Results")
        if "error" in results:
            st.error(f"Analysis failed: {results['error']}")
            return

        if "species" in results:
            self._display_species_results(results["species"])
        if "lifecycle" in results:
            self._display_lifecycle_results(results["lifecycle"])
        if "diseases" in results:
            self._display_disease_results(results["diseases"])
        if "defects" in results:
            self._display_defect_results(results["defects"])
        if "larval_stages" in results:
            self._display_larval_stage_results(results["larval_stages"])

    def _display_recommendations(self, result, classifier_type, title="Recommendations:"):
        recommendations = self._get_recommended_actions(result, classifier_type)
        if recommendations:
            st.write(f"**{title}**")
            for rec in recommendations:
                st.write(f"• {rec}")

    def _display_species_results(self, species_result):
        st.markdown("---")
        st.write("### 🦋 Species Identification")
        col1, col2 = st.columns(2)

        with col1:
            st.success(f"**Predicted Species:** {species_result['predicted_class']}")
            st.write(f"**Confidence:** {species_result['confidence']:.1%}")

            details = species_result.get('details', {})
            st.write(f"**Scientific Name:** {details.get('scientific_name', 'Unknown')}")
            st.write(f"**Family:** {details.get('family', 'Unknown')}")
            if 'value' in details:
                st.write(f"**Estimated Value:** ₱{details['value']}")
            if details.get('plant'):
                plants = ", ".join(details['plant']) if isinstance(details['plant'], list) else details['plant']
                st.write(f"**Host Plants:** {plants}")
            if details.get('dailyConsumption'):
                st.write(f"**Daily Consumption:** {details['dailyConsumption']}g")

        with col2:
            st.write("**Top 3 Predictions:**")
            for i, pred in enumerate(species_result['top_3'], 1):
                st.write(f"{i}. {pred['class']} ({pred['confidence']:.1%})")

            _, quality_grade = self._calculate_health_score_and_grade(species_result, "Butterfly Species")
            st.write(f"**Quality Grade:** {quality_grade}")

            self._display_recommendations(species_result, "Butterfly Species")

    def _display_lifecycle_results(self, lifecycle_result):
        st.markdown("---")
        st.write("### 🐛 Lifecycle Stage")
        col1, col2 = st.columns(2)

        with col1:
            st.info(f"**Stage:** {lifecycle_result['predicted_class']} ({lifecycle_result['confidence']:.1%})")
            st.write(f"**Description:** {lifecycle_result['description']}")

        with col2:
            self._display_recommendations(lifecycle_result, "Life Stages", "Care Recommendations:")

    def _display_disease_results(self, disease_result):
        st.markdown("---")
        st.write("### 🦠 Larval Disease Detection")
        col1, col2 = st.columns(2)

        with col1:
            if disease_result['predicted_class'] == "Healthy":
                st.success(f"✅ {disease_result['predicted_class']} ({disease_result['confidence']:.1%})")
            else:
                st.warning(f"⚠️ {disease_result['predicted_class']} detected ({disease_result['confidence']:.1%})")
            st.write(f"**Treatment Information:** {disease_result['treatment']}")

        with col2:
            self._display_recommendations(disease_result, "Larval Diseases")

    def _display_defect_results(self, defect_result):
        st.markdown("---")
        st.write("### 🛡️ Pupae Defect Analysis")
        col1, col2 = st.columns(2)

        with col1:
            if defect_result['predicted_class'] in ("Healthy", "Healthy Pupae"):
                st.success(f"✅ {defect_result['predicted_class']} ({defect_result['confidence']:.1%})")
            else:
                st.warning(f"⚠️ {defect_result['predicted_class']} detected ({defect_result['confidence']:.1%})")
            st.write(f"**Quality Information:** {defect_result['quality_info']}")

        with col2:
            self._display_recommendations(defect_result, "Pupae Defects")

    def _display_larval_stage_results(self, larval_result):
        st.markdown("---")
        st.write("### 🐛 Larval Stages")
        st.info(f"**Stage:** {larval_result['predicted_class']} ({larval_result['confidence']:.1%})")
        st.write(f"**Description:** {larval_result['description']}")

    def _display_info_sections(self):
        """Reference information and classification history."""
        with st.expander("📚 Species Reference"):
            rows = []
            for name, info in BUTTERFLY_SPECIES_INFO.items():
                plants = info.get('plant', '')
                if isinstance(plants, list):
                    plants = ", ".join(plants)
                rows.append({
                    "Species": name,
                    "Scientific Name": info.get('scientific_name', ''),
                    "Family": info.get('family', ''),
                    "Host Plants": plants,
                })
            if rows:
                st.dataframe(pd.DataFrame(rows), use_container_width=True)

        with st.expander("📈 Classification History"):
            history = load_from_csv(CLASSIFICATION_CSV)
            if history is not None and not history.empty:
                st.dataframe(history, use_container_width=True)
                if 'species' in history.columns:
                    counts = history['species'].dropna().value_counts().reset_index()
                    counts.columns = ['species', 'count']
                    if not counts.empty:
                        fig = px.bar(counts, x='species', y='count', title="Species Classified")
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No classifications saved yet.")

    # ---------------------------------------------------------------- helpers
    def _calculate_health_score_and_grade(self, classification_result, classifier_type):
        health_score = 100.0

        details = classification_result.get('details', {})
        impact_score = details.get('impact_score')
        if impact_score is not None:
            health_score = (1 - impact_score) * 100

        if health_score >= 85:
            quality_grade = "A+"
        elif health_score >= 70:
            quality_grade = "B"
        elif health_score >= 50:
            quality_grade = "C"
        else:
            quality_grade = "D"

        if classification_result['predicted_class'] in ("Healthy", "Healthy Pupae"):
            health_score = 100.0
            quality_grade = "A+"

        return health_score, quality_grade

    def _get_recommended_actions(self, classification_result, classifier_type):
        recommendations = []
        class_name = classification_result['predicted_class']

        if classifier_type == "Larval Diseases":
            rec_info = LARVAL_DISEASES_INFO.get(class_name, {})
            for key in ('treatment_info', 'symptoms', 'mortality_rate', 'prevention'):
                if rec_info.get(key):
                    recommendations.append(str(rec_info[key]))

        elif classifier_type == "Pupae Defects":
            rec_info = PUPAE_DEFECTS_INFO.get(class_name, {})
            if rec_info.get('quality_info'):
                recommendations.append(rec_info['quality_info'])

        else:
            if class_name in BUTTERFLY_SPECIES_INFO:
                details = BUTTERFLY_SPECIES_INFO.get(class_name)
                if details and details.get('plant'):
                    plants = ", ".join(details['plant']) if isinstance(details['plant'], list) else details['plant']
                    recommendations.append(f"Ensure a steady supply of host plants like **{plants}**.")

            if class_name in LIFESTAGES_INFO:
                details = LIFESTAGES_INFO.get(class_name)
                if details and details.get('stages_info'):
                    recommendations.append(details['stages_info'])

        recommendations.append(
            "Maintain optimal temperature and humidity. Ensure proper ventilation and avoid overcrowding."
        )
        return [rec for rec in recommendations if rec]

    def _save_analysis_results(self, results):
        """Append classification results as one row in the CSV."""
        row = {
            'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'analysis_type': st.session_state.analysis_type,
            'user': st.session_state.username,
        }

        for key, label in [
            ("species", "species"),
            ("lifecycle", "lifecycle_stage"),
            ("diseases", "larval_disease"),
            ("defects", "pupae_defect"),
            ("larval_stages", "larval_stage"),
        ]:
            if key in results:
                row[label] = results[key]['predicted_class']
                row[f"{label}_confidence"] = round(results[key]['confidence'], 4)

        try:
            new_df = pd.DataFrame([row])
            existing = load_from_csv(CLASSIFICATION_CSV)
            if existing is not None and not existing.empty:
                new_df = pd.concat([existing, new_df], ignore_index=True)
            new_df.to_csv(CLASSIFICATION_CSV, index=False)
        except Exception as e:
            st.warning(f"Could not save results: {e}")


# --- Entry point used by app.py ---
def ai_classification_app():
    ButterflyApp().run()
