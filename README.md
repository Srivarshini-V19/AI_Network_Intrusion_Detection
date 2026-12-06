# AI-Based Network Intrusion Detection System

An Explainable AI-powered Network Intrusion Detection System (NIDS) that combines Machine Learning-based network traffic classification with passive live network traffic monitoring.

The project focuses on identifying potentially malicious network activity, reducing false positives, analysing attack categories, and presenting security insights through an interactive Streamlit dashboard.

## Project Overview

This project explores how Machine Learning and network traffic analysis can support cybersecurity.

It contains two complementary modules:

1. **Offline AI Detection:** Uses trained Machine Learning models and the UNSW-NB15 benchmark dataset to classify normal and malicious network traffic.
2. **Live Network Monitoring:** Captures IPv4 traffic involving the local computer, aggregates network flows, and generates heuristic security alerts.

## Key Features

- Binary classification: Normal vs Attack
- Multi-class network attack classification
- Decision Tree and Random Forest models
- Threshold-based false-positive reduction
- Explainable AI using feature importance
- Interactive Streamlit security dashboard
- Dataset-based detection simulator
- Passive live network packet capture
- Network flow analysis and protocol distribution
- Rule-based security alert generation
- Threat intelligence and simulated threat visualization

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Scapy
- Plotly
- Matplotlib
- Joblib
- Npcap (Windows packet capture support)

## Dataset

This project uses the **UNSW-NB15 dataset**, which contains normal and malicious network traffic.

Dataset dimensions:

| Dataset | Records |
|---|---:|
| Training | 175,341 |
| Testing | 82,332 |
| Features after preprocessing | 194 |

Place the required dataset CSV files inside the `dataset/` directory.

Obtain the dataset from its official UNSW-NB15 source.

## Machine Learning Models

Four Machine Learning models are implemented:

1. Decision Tree – Binary Classification
2. Random Forest – Binary Classification
3. Decision Tree – Multi-class Classification
4. Random Forest – Multi-class Classification

Binary classification identifies normal and attack traffic. Multi-class classification explores different network attack categories.

## False-Positive Reduction

Threshold tuning was performed on the Random Forest binary classifier.

The threshold was selected using a validation split and evaluated on the test set.

| Metric | Threshold 0.50 | Threshold 0.83 |
|---|---:|---:|
| Accuracy | 88.76% | 92.58% |
| Precision | 84.17% | 97.37% |
| Recall | 98.03% | 88.92% |
| F1-score | 90.57% | 92.95% |
| False Positive Rate | 22.59% | 2.94% |

The adjusted threshold reduced the false-positive rate substantially. However, recall also decreased, meaning more actual attacks were missed.

This demonstrates the trade-off between false alarms and missed attacks.

## Explainable AI

The project uses global feature importance from the trained Random Forest model to identify features that contribute to its predictions.

Some important features include:

- `sttl`
- `ct_state_ttl`
- `sload`
- `rate`
- `dload`
- `dttl`
- `dinpkt`
- `dmean`
- `ct_srv_dst`

These scores represent global model feature importance. They do not establish causation or explain every individual prediction.

## Interactive Dashboard

The Streamlit dashboard contains seven pages:

1. **Command Center** – Main security dashboard.
2. **Model Analytics** – Model performance and evaluation.
3. **Threat Intelligence** – Threat-related analysis and visualization.
4. **Explainable AI** – Global model feature importance.
5. **False Positive Control** – Threshold and false-positive analysis.
6. **Detection Simulator** – Offline dataset-based model inference.
7. **Live Network Monitoring** – Passive packet capture, flow analysis, and heuristic alerts.

The Threat Radar uses simulated indicators for visualization and does not represent actual real-time threat intelligence.

## Live Network Monitoring

The live monitoring module uses Scapy and Npcap to passively capture IPv4 network traffic involving the local computer.

### Features

- Captures local computer network traffic for a selected duration.
- Counts captured packets.
- Groups packets into directed network flows.
- Displays source and destination IP addresses.
- Identifies TCP, UDP, and other IP traffic.
- Calculates packet and byte counts.
- Displays protocol distribution.
- Generates heuristic security alerts.

### Rule-Based Detection

The current prototype uses three initial detection rules:

- High packet count in a single flow.
- High data transfer in a single flow.
- Unusually high number of destinations from one source.

These thresholds are initial demonstration heuristics and are not calibrated production security rules.

**Important:** Live Network Monitoring is a separate telemetry and rule-based detection module. It does not currently send live traffic through the trained Machine Learning model.

Alerts are indicators requiring investigation, not confirmed attacks. No alerts does not guarantee that a network is safe.

The module is intended for monitoring devices and networks that the user owns or is authorized to monitor.

## Project Structure

```text
AI_Network_Intrusion_Detection/
│
├── dataset/
├── models/
├── results/
│
├── src/
│   ├── analyze_dataset.py
│   ├── explain_model.py
│   ├── inspect_dataset.py
│   ├── preprocess.py
│   ├── reduce_false_positives.py
│   ├── train_models.py
│   └── live_monitor.py
│
├── .streamlit/
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Srivarshini-V19/AI_Network_Intrusion_Detection.git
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

### 6. Windows packet capture setup

Install Npcap on Windows to enable live packet capture.

Ensure the Npcap service is running and the application has the required packet-capture permissions.

### 7. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

## Reproducing the Machine Learning Experiments

After placing the dataset files in the `dataset/` directory, run the following commands from the project root:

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

- Machine Learning predictions are based on the UNSW-NB15 benchmark dataset.
- Live monitoring uses separate heuristic rules, not the trained AI model.
- Live capture currently focuses on IPv4 traffic involving the local computer.
- Flow aggregation does not yet provide complete bidirectional session analysis.
- Rule thresholds require further validation against representative network traffic.
- Threshold tuning involves a trade-off between false positives and missed attacks.
- Rare attack categories have limited training examples.
- Feature importance provides global insights, not causal explanations.

## Future Improvements

- Integrate validated live traffic feature extraction with the trained ML model.
- Add SHAP-based individual prediction explanations.
- Improve bidirectional network flow analysis.
- Develop adaptive anomaly detection.
- Improve alert prioritization and severity scoring.
- Integrate verified threat intelligence feeds.
- Evaluate performance on additional network datasets.

## Project Objective

To explore how Artificial Intelligence, Machine Learning, and network traffic analysis can contribute to identifying suspicious network activity and supporting cybersecurity monitoring.
