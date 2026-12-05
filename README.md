# AI-Based Network Intrusion Detection System

An Explainable AI-powered Network Intrusion Detection System (NIDS) that uses Machine Learning to classify network traffic as normal or potentially malicious.

The project focuses on network attack detection, false-positive reduction, model evaluation, and explainable threat analysis using the UNSW-NB15 dataset.

## Project Overview

This project explores how Machine Learning can support network security by identifying suspicious network traffic.

It includes:
- Binary classification: Normal vs Attack
- Multi-class attack classification
- Random Forest and Decision Tree models
- Threshold-based false-positive control
- Explainable AI using feature importance
- Interactive Streamlit dashboard
- Dataset-based network detection simulator
- Threat intelligence and traffic analysis

**Note:** This is an offline research and portfolio prototype. It does not currently capture or monitor live network traffic.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
- Joblib

## Dataset

This project uses the **UNSW-NB15 dataset**, a network intrusion detection dataset containing normal and malicious network traffic.

Dataset files used:

- `UNSW_NB15_training-set.csv`
- `UNSW_NB15_testing-set.csv`

Dataset dimensions:

| Dataset | Records |
|---|---:|
| Training | 175,341 |
| Testing | 82,332 |
| Features after preprocessing | 194 |

Obtain the dataset from its official UNSW-NB15 source and place the CSV files inside the `dataset/` directory.

## Machine Learning Models

The project experiments with four models:

1. Decision Tree – Binary Classification
2. Random Forest – Binary Classification
3. Decision Tree – Multi-class Classification
4. Random Forest – Multi-class Classification

The binary classification task identifies whether network traffic is normal or an attack. Multi-class classification explores different attack categories.

## False-Positive Reduction

A threshold-tuning experiment was performed on the Random Forest binary classifier.

The threshold was selected using a validation split and then evaluated on the official test set.

| Metric | Default threshold (0.50) | Adjusted threshold (0.83) |
|---|---:|---:|
| Accuracy | 88.76% | 92.58% |
| Precision | 84.17% | 97.37% |
| Recall | 98.03% | 88.92% |
| F1-score | 90.57% | 92.95% |
| False Positive Rate | 22.59% | 2.94% |

The adjusted threshold reduced the false-positive rate substantially. However, it also reduced recall, meaning more actual attacks were missed.

These results demonstrate the trade-off between false alarms and missed attacks. The adjusted threshold should not be considered universally better for every security environment.

## Explainable AI

The project uses feature importance from the trained Random Forest model to identify features that contribute most to its predictions.

Some of the highest-ranked features include:

- `sttl`
- `ct_state_ttl`
- `sload`
- `rate`
- `dload`
- `dttl`
- `dinpkt`
- `dmean`
- `ct_srv_dst`

These are global model feature-importance scores. They do not establish causation or explain every individual prediction.

## Interactive Dashboard

The Streamlit dashboard includes:

- Command Center
- Model Analytics
- Threat Intelligence
- Explainable AI
- False Positive Control
- Detection Simulator
- Simulated Threat Radar

The Threat Radar uses simulated indicators for visualization. It does not represent real-time packets or live threats.

## Project Structure

```text
AI_Network_Intrusion_Detection/
│
├── dataset/
│   ├── UNSW_NB15_training-set.csv
│   └── UNSW_NB15_testing-set.csv
│
├── models/
│   ├── decision_tree_binary.pkl
│   ├── decision_tree_multi.pkl
│   ├── random_forest_binary.pkl
│   ├── random_forest_binary_threshold.pkl
│   ├── random_forest_multi.pkl
│   ├── preprocessor.pkl
│   └── processed_data.pkl
│
├── src/
│   ├── analyze_dataset.py
│   ├── explain_model.py
│   ├── inspect_dataset.py
│   ├── preprocess.py
│   ├── reduce_false_positives.py
│   └── train_models.py
│
├── results/
├── .streamlit/
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd AI_Network_Intrusion_Detection
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

## Reproducing the Experiments

Run these commands from the project root after placing the dataset files in the `dataset/` folder:

```bash
python src/preprocess.py
python src/train_models.py
python src/reduce_false_positives.py
python src/explain_model.py
```

Then launch the dashboard:

```bash
python -m streamlit run app.py
```

## Limitations

- Uses the UNSW-NB15 benchmark dataset rather than live network traffic.
- Detection performance depends on the dataset and its distribution.
- Threshold adjustment involves a trade-off between false positives and missed attacks.
- Rare attack categories have limited training examples.
- Feature importance provides global model insights, not causal explanations.

## Future Improvements

- Live network packet capture and analysis
- SHAP-based prediction explanations
- Real-time alert generation
- Integration with threat intelligence feeds