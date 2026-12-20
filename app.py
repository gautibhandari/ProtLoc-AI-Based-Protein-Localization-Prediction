
import streamlit as st
import torch
import pandas as pd
import joblib

from transformers import AutoTokenizer, AutoModel

# 1. ESM-2 model name
MODEL_NAME = "facebook/esm2_t6_8M_UR50D"

# 2. Load trained classification model
best_model = joblib.load(
    "C:/Users/local_admin/Desktop/ProtLoc/model/protloc_logistic_regression.pkl")

# 3. Select device
device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

# 4. Load ESM-2 model and tokenizer
@st.cache_resource
def load_esm_model():

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    esm_model = AutoModel.from_pretrained(MODEL_NAME)

    esm_model = esm_model.to(device)
    esm_model.eval()

    return tokenizer, esm_model

tokenizer, esm_model = load_esm_model()

# 5. Webpage title
st.title("ProtLoc: Protein Subcellular Localization")

st.write(
    "Predict the cellular location of a protein using its amino acid sequence."
)

# 6. Protein sequence input
st.subheader("Enter Protein Sequence")

sequence = st.text_area(
    "Paste your amino acid sequence below:",
    height=150,
    placeholder="Example: MKTIIALSYIFCLVF..."
)

predict_button = st.button("Predict Location")


# 7. Generate ESM-2 embedding
def generate_embedding(sequence):

    inputs = tokenizer(
        sequence,
        return_tensors="pt",
        return_special_tokens_mask=True
    )

    special_mask = inputs.pop("special_tokens_mask")

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    special_mask = special_mask.to(device)

    with torch.no_grad():

        outputs = esm_model(**inputs)

        hidden = outputs.last_hidden_state

        mask = inputs["attention_mask"] * (1 - special_mask)
        mask = mask.unsqueeze(-1)

        embedding = (
            (hidden * mask).sum(dim=1)
            / mask.sum(dim=1).clamp(min=1)
        )

    return embedding.cpu().numpy()


# 8. Predict protein location
def predict_location(sequence):

    embedding = generate_embedding(sequence)

    feature_df = pd.DataFrame(
        embedding,
        columns=[f"ESM_{i}" for i in range(320)]
    )

    prediction = best_model.predict(feature_df)

    probabilities = best_model.predict_proba(feature_df)

    return prediction[0], probabilities[0]


# 9. Run prediction
if predict_button:

    if not sequence.strip():

        st.warning("Please enter a protein sequence.")

    else:

        sequence = "".join(sequence.split()).upper()

        valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWY")

        if not all(aa in valid_amino_acids for aa in sequence):

            st.error(
                "Invalid sequence! Please use standard amino acid letters only."
            )

        elif len(sequence) > 1022:

            st.error(
                "Sequence is too long. Maximum allowed length is 1022 amino acids."
            )

        else:

            with st.spinner("Analyzing protein sequence..."):

                predicted_location, probabilities = predict_location(sequence)

            st.success("Prediction Completed!")

            st.subheader("Predicted Location")

            st.write(f"### {predicted_location}")

            st.subheader("Prediction Probabilities")

            for location, probability in zip(
                best_model.classes_,
                probabilities
            ):

                st.write(
                    f"**{location}: {probability * 100:.2f}%**"
                )

                st.progress(float(probability))
