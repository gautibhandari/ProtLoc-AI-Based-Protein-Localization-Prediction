# ProtLoc-AI-Based-Protein-Localization-Prediction
An AI/ML-based bioinformatics project that uses ESM-2 protein embeddings and Machine Learning to predict protein subcellular localization from amino acid sequences across five cellular compartments.

Project Overview
ProtLoc is a machine learning-based application that predicts the possible subcellular localization of a protein from its amino acid sequence.
Knowing where a protein is located inside a cell is important for understanding its biological function. Experimental localization techniques can be time-consuming and expensive. ProtLoc aims to provide an initial computational prediction using protein sequence information.
The application uses ESM-2 (Evolutionary Scale Modeling) to extract protein sequence embeddings and a machine learning classifier to predict localization.

Objectives
•	Predict protein subcellular localization from amino acid sequences.
•	Use a pretrained protein language model (ESM-2) for feature extraction.
•	Train and evaluate multiple machine learning algorithms.
•	Develop an interactive web application using Streamlit.
•	Explore the application of AI/ML in bioinformatics and protein research.

Predicted Localization Classes
The model predicts five subcellular localization categories:
1.	Cytoplasm
2.	Nucleus
3.	Mitochondria
4.	Membrane
5.	Secreted

Dataset
Protein sequences and their corresponding subcellular localization annotations were collected from the UniProt/Swiss-Prot database.
Dataset details:
•	Total protein sequences: 454
•	Feature extraction method: ESM-2
•	Embedding dimensions: 320
•	Target variable: Subcellular localization
•	Number of localization classes: 5

Class Distribution
Localization	Number of Proteins
Nucleus	152
Membrane	128
Cytoplasm	90
Secreted	48
Mitochondria	36
Total	454

Methodology
1. Data Collection
Protein sequences and localization annotations were retrieved from UniProt/Swiss-Prot.
2. Data Preprocessing
•	Removed records with missing localization annotations.
•	Cleaned and organized protein sequence data.
•	Prepared sequences for ESM-2 feature extraction.
3. Feature Extraction Using ESM-2
Used the pretrained model:
facebook/esm2_t6_8M_UR50D
ESM-2 converts protein sequences into numerical representations called embeddings.
Mean pooling was applied to generate a 320-dimensional feature vector for each protein.
4. Machine Learning Model Development
The following algorithms were evaluated:
•	Logistic Regression
•	Random Forest
•	Extra Trees
•	Support Vector Machine (SVM)
•	Gradient Boosting
Logistic Regression was selected as the final model based on its cross-validation performance.
Hyperparameter tuning was performed using GridSearchCV with macro F1-score as the optimization metric.
5. Model Evaluation
The models were evaluated using:
•	Accuracy
•	Precision
•	Recall
•	F1-score
•	Confusion Matrix
•	Stratified cross-validation

**Best Logistic Regression cross-validation macro F1-score: approximately 0.589.**
**Note: This is the cross-validation score from the model development process, not an independent test-set performance**  **estimate.**

6. Web Application Development
A web application was developed using Streamlit.
Users can:
•	Enter a protein amino acid sequence.
•	Submit the sequence for prediction.
•	View the predicted subcellular localization.
•	View probability scores for all five classes.

Technology Stack
Category	Technologies
Programming Language	Python
Data Processing	Pandas, NumPy
Deep Learning	PyTorch, Transformers
Protein Language Model	ESM-2
Machine Learning	Scikit-learn
Model Evaluation	Scikit-learn
Web Application	Streamlit
Database	UniProt/Swiss-Prot
Model Saving	Joblib

Project Structure
ProtLoc/
│
├── data/
│   ├── raw/
│   └── processed/
│       ├── uniprot_cleaned.csv
│       └── esm2_features.csv
├── models/
│   └── protloc_logistic_regression.pkl
│
├── notebooks/
│   ├── 1_data_collection.ipynb
│   ├── 2_esm2_feature_extraction.ipynb
│   └── 3_model_training.ipynb
│
├── venv
├── app.py
└── README.md

Preliminary Biological Validation
The application was tested using selected protein sequences with known UniProt annotations.
Protein	UniProt ID	           Reference Localization	    Prediction	     Observation
Human Insulin	P01308	          Secreted	                 Secreted	        Match
Histone H4	P62805	            Nucleus	                   Nucleus        	Match
Transferrin Receptor 1	P02786	Membrane	                 Membrane	        Match
GAPDH	P04406	Cytoplasm /       Nucleus	                   Nucleus	        Different from primary expected location
Cytochrome c	P99999	          Mitochondria	             Nucleus	        Mismatch
These tests are preliminary biological checks and are not a substitute for independent model evaluation or experimental validation.

Strengths
•	Uses a pretrained protein language model for feature extraction.
•	Provides automated localization predictions.
•	Supports five localization categories.
•	Offers an interactive Streamlit interface.
•	Demonstrates integration of protein biology, bioinformatics, and machine learning.

Limitations
•	The dataset contains only 454 protein sequences.
•	The dataset has an imbalance across localization classes.
•	The model predicts only one localization per protein.
•	Predictions may not generalize well to unseen protein families.
•	The model does not directly incorporate protein structure or post-translational modifications.
•	Predicted probabilities are not necessarily calibrated confidence scores.
•	Predictions have not been experimentally validated.

Future Improvements
•	Expand the dataset using additional experimentally annotated UniProt proteins.
•	Improve performance on underrepresented localization classes.
•	Explore multi-label classification for proteins with multiple localizations.
•	Experiment with advanced machine learning and deep learning models.
•	Integrate protein structural information.
•	Add FASTA file upload and batch prediction.
•	Include model interpretation and downloadable prediction reports.
•	Perform rigorous independent and homology-aware validation.

Conclusion
ProtLoc demonstrates how protein language models and machine learning can be combined to develop a computational tool for predicting protein subcellular localization.
The project provides a foundation for exploring AI-driven bioinformatics applications and can be further improved through larger datasets, advanced models, and independent biological validation.

References
•	UniProt: https://www.uniprot.org/
•	ESM-2: https://github.com/facebookresearch/esm
•	Hugging Face Transformers: https://huggingface.co/docs/transformers/
•	Scikit-learn: https://scikit-learn.org/
•	Streamlit: https://streamlit.io/
