import datetime
import os
from io import BytesIO

import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf
from PIL import Image

from Data.butterfly_species_info import (
    BUTTERFLY_SPECIES_INFO,
    LARVAL_DISEASES_INFO,
    LIFESTAGES_INFO,
    PUPAE_DEFECTS_INFO,
    SPECIES_HOST_PLANTS,
)
from utils.csv_handlers import save_to_csv


MODEL_DIR = './model'
IMAGE_SIZE = (180, 180)
CLASSIFICATION_CSV = 'ai_classifications.csv'


@st.cache_resource
def load_model(model_name):
    """Load a TensorFlow model once and cache it in Streamlit."""
    model_path = os.path.join(MODEL_DIR, model_name)
    if not os.path.exists(model_path):
        st.error(f"Model not found at: {model_path}. Please ensure the model is saved there.")
        return None

    try:
        return tf.keras.models.load_model(model_path)
    except Exception as exc:
        st.error(f"Error loading {model_name}: {exc}")
        return None


def load_classification_csv(filename):
    """Load a CSV safely, returning an empty DataFrame when it is missing or invalid."""
    if not os.path.exists(filename):
        return pd.DataFrame()

    try:
        return pd.read_csv(filename, on_bad_lines='skip')
    except Exception as exc:
        print(f"Error loading CSV: {exc}")
        return pd.DataFrame()


class ButterflyApp:
    def __init__(self):
        st.set_page_config(
            page_title="AI Butterfly Classification",
            page_icon="🦋",
            layout="wide",
        )
        self._initialize_session_state()
        self._models = self._load_all_models()
        self._class_info = self._get_class_info()

    def _initialize_session_state(self):
        if 'image' not in st.session_state:
            st.session_state.image = None
        if 'analysis_type' not in st.session_state:
            st.session_state.analysis_type = "Complete Analysis (All Models)"
        if 'analysis_results' not in st.session_state:
            st.session_state.analysis_results = None
        if 'username' not in st.session_state:
            st.session_state.username = "Guest User"

    def _load_all_models(self):
        return {
            'butterfly_species_model': load_model('model_Butterfly_Species.h5'),
            'lifestages_model': load_model('model_Life_Stages.h5'),
            'pupaedefects_model': load_model('model_Pupae_Defects.h5'),
            'larvaldiseases_model': load_model('model_Larval_Diseases.h5'),
        }

    def _get_class_info(self):
        species_info = dict(BUTTERFLY_SPECIES_INFO)
        for species_name, host_info in SPECIES_HOST_PLANTS.items():
            if species_name in species_info:
                species_info[species_name].update(host_info)

        return {
            'butterfly_species_info': species_info,
            'butterfly_species_names': list(BUTTERFLY_SPECIES_INFO.keys()),
            'lifestages_info': LIFESTAGES_INFO,
            'lifestages_names': list(LIFESTAGES_INFO.keys()),
            'pupaedefects_info': PUPAE_DEFECTS_INFO,
            'pupaedefects_names': list(PUPAE_DEFECTS_INFO.keys()),
            'larvaldiseases_info': LARVAL_DISEASES_INFO,
            'larvaldiseases_names': list(LARVAL_DISEASES_INFO.keys()),
        }

    def run(self):
        st.title("🤖 AI Butterfly Classification System")
        st.caption("CNN-powered analysis for species identification, lifecycle stages, and health assessment")
        self._display_main_ui()
        st.markdown("---")
        self._display_info_sections()

    def _display_main_ui(self):
        st.session_state.analysis_type = st.selectbox("Analysis Type", [
            "Complete Analysis (All Models)",
            "Species Identification",
            "Lifecycle Stage",
            "Larval Disease Detection",
            "Pupae Defect Analysis",
        ])

        upload_option = st.radio("Image Source", ["Upload File", "Camera Capture"])

        if upload_option == "Upload File":
            uploaded_file = st.file_uploader(
                "Upload Butterfly Image",
                type=["jpg", "jpeg", "png"],
                help="Upload a clear image of the butterfly/larva/pupa for analysis",
            )
            if uploaded_file:
                st.session_state.image = Image.open(uploaded_file).convert("RGB")
        else:
            camera_image = st.camera_input("Take a photo")
            if camera_image:
                st.session_state.image = Image.open(camera_image).convert("RGB")

        if st.session_state.image:
            self._display_image_and_analysis_button()

    def _display_image_and_analysis_button(self):
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(st.session_state.image, caption="Uploaded Image", use_container_width=True)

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

    def _perform_classification(self):
        results = {}

        try:
            img_buffer = BytesIO()
            st.session_state.image.save(img_buffer, format='PNG')
            analysis_type = st.session_state.analysis_type

            if analysis_type in ("Complete Analysis (All Models)", "Species Identification"):
                img_buffer.seek(0)
                result = self._classify_image(
                    img_buffer,
                    self._models['butterfly_species_model'],
                    self._class_info['butterfly_species_names'],
                    self._class_info['butterfly_species_info'],
                )
                if result:
                    results["species"] = {
                        "predicted_class": result['class_name'],
                        "confidence": result['score'] / 100,
                        "top_3": [
                            {"class": item['class_name'], "confidence": item['score'] / 100}
                            for item in result['top_predictions']
                        ],
                        "details": result,
                    }

            if analysis_type in ("Complete Analysis (All Models)", "Lifecycle Stage"):
                img_buffer.seek(0)
                result = self._classify_image(
                    img_buffer,
                    self._models['lifestages_model'],
                    self._class_info['lifestages_names'],
                    self._class_info['lifestages_info'],
                )
                if result:
                    results["lifecycle"] = {
                        "predicted_class": result['class_name'],
                        "confidence": result['score'] / 100,
                        "description": result.get('stages_info', 'No description available'),
                        "details": result,
                    }

            if analysis_type in ("Complete Analysis (All Models)", "Larval Disease Detection"):
                img_buffer.seek(0)
                result = self._classify_image(
                    img_buffer,
                    self._models['larvaldiseases_model'],
                    self._class_info['larvaldiseases_names'],
                    self._class_info['larvaldiseases_info'],
                )
                if result:
                    results["diseases"] = {
                        "predicted_class": result['class_name'],
                        "confidence": result['score'] / 100,
                        "treatment": result.get('treatment_info', 'No treatment information available'),
                        "details": result,
                    }

            if analysis_type in ("Complete Analysis (All Models)", "Pupae Defect Analysis"):
                img_buffer.seek(0)
                result = self._classify_image(
                    img_buffer,
                    self._models['pupaedefects_model'],
                    self._class_info['pupaedefects_names'],
                    self._class_info['pupaedefects_info'],
                )
                if result:
                    results["defects"] = {
                        "predicted_class": result['class_name'],
                        "confidence": result['score'] / 100,
                        "quality_info": result.get('quality_info', 'No quality information available'),
                        "details": result,
                    }

        except Exception as exc:
            st.error(f"Classification error: {exc}")
            results["error"] = str(exc)

        return results

    def _classify_image(self, image_file, model, class_names, details_dict=None):
        if model is None:
            return None

        try:
            image = Image.open(image_file).convert("RGB")
            img_resized = image.resize(IMAGE_SIZE)
            img_array = tf.keras.utils.img_to_array(img_resized)
            img_array = tf.expand_dims(img_array, 0)

            predictions = model.predict(img_array, verbose=0)
            prediction_array = np.asarray(predictions[0], dtype="float32")
            result = tf.nn.softmax(prediction_array).numpy()

            top_indices = np.argsort(result)[::-1][:3]
            top_predictions = []
            for index in top_indices:
                index = int(index)
                if index < len(class_names):
                    top_predictions.append({
                        "class_name": class_names[index],
                        "score": float(result[index] * 100),
                    })

            predicted_index = int(np.argmax(result))
            predicted_score = float(result[predicted_index] * 100)

            if predicted_index < len(class_names):
                predicted_name = class_names[predicted_index]
                result_data = {
                    "class_name": predicted_name,
                    "score": predicted_score,
                    "index": predicted_index,
                    "top_predictions": top_predictions,
                    "model_details": details_dict,
                }
                if details_dict and predicted_name in details_dict:
                    result_data.update(details_dict[predicted_name])
                return result_data

            return {
                "class_name": "Unknown Class",
                "score": 0.0,
                "index": predicted_index,
                "top_predictions": [],
            }
        except Exception as exc:
            st.error(f"Error during image classification: {exc}")
            return None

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

            if details.get('plant'):
                plants = details['plant']
                plants_text = ", ".join(plants) if isinstance(plants, list) else plants
                st.write(f"**Host Plants:** {plants_text}")
            if details.get('dailyConsumption'):
                st.write(f"**Daily Consumption:** {details['dailyConsumption']}g")

        with col2:
            st.write("**Top 3 Predictions:**")
            for index, prediction in enumerate(species_result['top_3'], 1):
                st.write(f"{index}. {prediction['class']} ({prediction['confidence']:.1%})")

            recommendations = self._get_recommended_actions(species_result, "Butterfly Species")
            if recommendations:
                st.write("**Recommendations:**")
                for recommendation in recommendations:
                    st.write(f"• {recommendation}")

    def _display_lifecycle_results(self, lifecycle_result):
        st.markdown("---")
        st.write("### 🔄 Lifecycle Stage")
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Stage:** {lifecycle_result['predicted_class']} ({lifecycle_result['confidence']:.1%})")
            st.write(f"**Description:** {lifecycle_result['description']}")
        with col2:
            recommendations = self._get_recommended_actions(lifecycle_result, "Life Stages")
            if recommendations:
                st.write("**Care Recommendations:**")
                for recommendation in recommendations:
                    st.write(f"• {recommendation}")

    def _display_disease_results(self, disease_result):
        st.markdown("---")
        st.write("### 🏥 Disease Detection")
        col1, col2 = st.columns(2)
        with col1:
            if disease_result['predicted_class'] == "Healthy":
                st.success(f"✅ {disease_result['predicted_class']} ({disease_result['confidence']:.1%})")
            else:
                st.warning(f"⚠️ {disease_result['predicted_class']} detected ({disease_result['confidence']:.1%})")
            st.write(f"**Treatment Information:** {disease_result['treatment']}")
        with col2:
            recommendations = self._get_recommended_actions(disease_result, "Larval Diseases")
            if recommendations:
                st.write("**Recommendations:**")
                for recommendation in recommendations:
                    st.write(f"• {recommendation}")

    def _display_defect_results(self, defect_result):
        st.markdown("---")
        st.write("### 🔍 Quality Assessment")
        col1, col2 = st.columns(2)
        with col1:
            if defect_result['predicted_class'] == "Healthy Pupae":
                st.success(f"✅ {defect_result['predicted_class']} ({defect_result['confidence']:.1%})")
            else:
                st.warning(f"⚠️ {defect_result['predicted_class']} detected ({defect_result['confidence']:.1%})")
            st.write(f"**Quality Information:** {defect_result['quality_info']}")
        with col2:
            recommendations = self._get_recommended_actions(defect_result, "Pupae Defects")
            if recommendations:
                st.write("**Recommendations:**")
                for recommendation in recommendations:
                    st.write(f"• {recommendation}")

    def _get_recommended_actions(self, classification_result, classifier_type):
        recommendations = []
        class_name = classification_result['predicted_class']

        if classifier_type == "Larval Diseases":
            rec_info = LARVAL_DISEASES_INFO.get(class_name, {})
            if rec_info:
                treatment = rec_info.get('treatment_info')
                prevention = rec_info.get('prevention')
                if treatment:
                    recommendations.append(treatment)
                if prevention:
                    recommendations.append(f"Prevention: {prevention}")

        elif classifier_type == "Pupae Defects":
            rec_info = PUPAE_DEFECTS_INFO.get(class_name, {})
            if rec_info:
                quality_info = rec_info.get('quality_info')
                if quality_info:
                    recommendations.append(quality_info)

        elif class_name in BUTTERFLY_SPECIES_INFO:
            host_info = SPECIES_HOST_PLANTS.get(class_name, {})
            plants = host_info.get('plant')
            if plants:
                plants_text = ", ".join(plants) if isinstance(plants, list) else plants
                recommendations.append(f"Ensure a steady supply of host plants like **{plants_text}**.")

        if classifier_type == "Life Stages" and class_name in LIFESTAGES_INFO:
            stage_info = LIFESTAGES_INFO[class_name]
            if stage_info.get('stages_info'):
                recommendations.append(stage_info['stages_info'])

        recommendations.append("Maintain optimal temperature and humidity. Ensure proper ventilation and avoid overcrowding.")
        return list(dict.fromkeys(recommendation for recommendation in recommendations if recommendation))

    def _save_analysis_results(self, results):
        analysis_data = {
            'timestamp': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'analysis_type': st.session_state.analysis_type,
            'user': st.session_state.username,
        }

        if "species" in results:
            analysis_data.update({
                'predicted_species': results["species"]["predicted_class"],
                'species_confidence': results["species"]["confidence"],
            })
        if "lifecycle" in results:
            analysis_data.update({
                'predicted_stage': results["lifecycle"]["predicted_class"],
                'stage_confidence': results["lifecycle"]["confidence"],
            })
        if "diseases" in results:
            analysis_data.update({
                'predicted_disease': results["diseases"]["predicted_class"],
                'disease_confidence': results["diseases"]["confidence"],
            })
        if "defects" in results:
            analysis_data.update({
                'predicted_defect': results["defects"]["predicted_class"],
                'defect_confidence': results["defects"]["confidence"],
            })

        save_to_csv(CLASSIFICATION_CSV, analysis_data)

    def _display_info_sections(self):
        self._display_model_info()
        st.markdown("---")
        self._display_recent_classifications()

    def _display_model_info(self):
        st.subheader("🤖 Model Information")
        models = [
            "model_Butterfly_Species.h5",
            "model_Life_Stages.h5",
            "model_Pupae_Defects.h5",
            "model_Larval_Diseases.h5",
        ]

        col1, col2 = st.columns(2)
        with col1:
            st.write("**Available Models:**")
            for model_name in models:
                model_path = os.path.join(MODEL_DIR, model_name)
                if os.path.exists(model_path):
                    st.success(f"✅ {model_name}")
                else:
                    st.error(f"❌ {model_name} (Missing)")

        with col2:
            st.write("**Model Capabilities:**")
            st.write("🦋 **Species:** 18 butterfly/moth species")
            st.write("🔄 **Stages:** 4 lifecycle stages")
            st.write("🏥 **Diseases:** 4 larval disease types")
            st.write("🔍 **Defects:** 6 pupae defect types")

    def _display_recent_classifications(self):
        st.subheader("📊 Recent Classifications")
        classifications_df = load_classification_csv(CLASSIFICATION_CSV)

        if not classifications_df.empty:
            dataframe = classifications_df.copy()
            if 'timestamp' in dataframe.columns:
                dataframe = dataframe.sort_values('timestamp', ascending=False)

            st.dataframe(dataframe.head(10), use_container_width=True)

            st.write("**Classification Statistics:**")
            col1, col2, col3, col4, col5, col6 = st.columns(6)

            with col1:
                st.metric("Total Classifications", len(classifications_df))
            with col2:
                count = classifications_df['predicted_species'].notna().sum() if 'predicted_species' in classifications_df else 0
                st.metric("Species Identified", count)
            with col3:
                count = classifications_df['predicted_stage'].notna().sum() if 'predicted_stage' in classifications_df else 0
                st.metric("Life Stages Classified", count)
            with col4:
                count = classifications_df['predicted_disease'].notna().sum() if 'predicted_disease' in classifications_df else 0
                st.metric("Larval Diseases Classified", count)
            with col5:
                count = classifications_df['predicted_defect'].notna().sum() if 'predicted_defect' in classifications_df else 0
                st.metric("Pupae Defects Classified", count)
            with col6:
                today = datetime.date.today().strftime('%Y-%m-%d')
                if 'timestamp' in classifications_df:
                    today_count = len(classifications_df[classifications_df['timestamp'].astype(str).str.startswith(today)])
                else:
                    today_count = 0
                st.metric("Today's Classifications", today_count)
        else:
            st.info("No classifications performed yet. Upload an image to get started!")


def ai_classification_app():
    app = ButterflyApp()
    app.run()


if __name__ == '__main__':
    ai_classification_app()

