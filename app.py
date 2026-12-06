
import os
import joblib
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime
from src.live_monitor import (
    capture_live_traffic,
    detect_suspicious_activity
)

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Cyber Defence Command",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background: #050811;
    color: #F4F8FF;
}

[data-testid="stHeader"] {
    background: #050811;
}

[data-testid="stSidebar"] {
    background: #091426;
    border-right: 1px solid #087EFF;
}

.stApp h1 {
    color: #00D9FF;
    font-weight: 900;
}

.stApp h2 {
    color: #38BFFF;
    font-weight: 800;
}

.stApp h3 {
    color: #79D5FF;
}

.stApp p, .stApp label, .stApp li {
    color: #EAF3FF;
}

[data-testid="stMetric"] {
    background: #101E34;
    border: 1px solid #1769B2;
    border-radius: 13px;
    padding: 17px;
}

[data-testid="stMetricLabel"] {
    color: #BBD8F5;
}

[data-testid="stMetricValue"] {
    color: #27D5FF;
}

.stButton button {
    background: #087EFF;
    color: white;
    border: 1px solid #21D5FF;
    border-radius: 9px;
    font-weight: bold;
}

.stButton button:hover {
    background: #005BC7;
    box-shadow: 0 0 12px #087EFF;
}

div[data-baseweb="select"] > div {
    background: #101E34;
    border-color: #168BFF;
}

[data-testid="stDataFrame"] {
    border: 1px solid #1769B2;
    border-radius: 10px;
}

hr {
    border-color: #24466B;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# FILE LOADING
# =====================================================

def load_csv(filename):
    path = os.path.join("results", filename)

    if os.path.exists(path):
        try:
            return pd.read_csv(path)
        except Exception:
            return None

    return None


comparison = load_csv("model_comparison.csv")
importance = load_csv("feature_importance.csv")
threshold_data = load_csv("threshold_analysis.csv")
fp_data = load_csv("false_positive_comparison.csv")


# =====================================================
# LOAD DATASET SUMMARY
# =====================================================

@st.cache_data
def load_dataset_summary():

    path = os.path.join(
        "dataset",
        "UNSW_NB15_training-set.csv"
    )

    if not os.path.exists(path):
        return None, None

    data = pd.read_csv(path)

    binary = None
    categories = None

    if "label" in data.columns:
        binary = (
            data["label"]
            .map({0: "Normal", 1: "Attack"})
            .fillna(data["label"].astype(str))
            .value_counts()
        )

    if "attack_cat" in data.columns:
        categories = (
            data["attack_cat"]
            .fillna("Unknown")
            .value_counts()
        )

    return binary, categories


binary_distribution, attack_distribution = (
    load_dataset_summary()
)


# =====================================================
# HEADER
# =====================================================

st.title("🛡️ CYBER DEFENCE COMMAND")

st.subheader(
    "AI-POWERED NETWORK INTRUSION DETECTION SYSTEM"
)

st.caption(
    "INTELLIGENT THREAT ANALYTICS  |  "
    "MACHINE LEARNING  |  EXPLAINABLE AI"
)

st.markdown(
    "🟢 **RESEARCH INTERFACE ACTIVE**"
)

st.divider()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🛡️ CYBER COMMAND")

st.sidebar.caption("CONTROL & NAVIGATION")

page = st.sidebar.radio(
    "SELECT MODULE",
    [
        "Command Center",
        "Model Analytics",
        "Threat Intelligence",
        "Explainable AI",
        "False Positive Control",
        "Detection Simulator",
        "Live Network Monitoring"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("SYSTEM INFORMATION")

st.sidebar.write("Dataset: UNSW-NB15")
st.sidebar.write("Models: 4")
st.sidebar.write("Features: 194")
st.sidebar.write("Environment: Offline Research")

st.sidebar.divider()

st.sidebar.caption(
    "DEFENCE-INSPIRED RESEARCH PROTOTYPE"
)



# =====================================================
# ADVANCED DEFENCE COMMAND CENTER
# =====================================================

if page == "Command Center":

    st.header("DEFENCE COMMAND CENTER")

    st.caption(
        "AI-POWERED CYBER SECURITY | NETWORK INTELLIGENCE | "
        "THREAT ANALYTICS"
    )

    # -------------------------------------------------
    # CUSTOM DASHBOARD STYLE
    # -------------------------------------------------

    st.markdown("""
    <style>
    .command-card {
        background: linear-gradient(135deg, #10233d, #091321);
        border: 1px solid #087eae;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 10px;
        min-height: 115px;
    }

    .command-label {
        color: #8db9d9;
        font-size: 13px;
        font-weight: bold;
        letter-spacing: 1px;
    }

    .command-value {
        color: #00dcff;
        font-size: 27px;
        font-weight: bold;
        margin-top: 9px;
    }

    .command-small {
        color: #c5d9e9;
        font-size: 12px;
        margin-top: 5px;
    }

    .section-panel {
        background: #0b192b;
        border-left: 4px solid #00cfff;
        padding: 13px;
        border-radius: 7px;
        margin: 8px 0;
        color: #e5f4ff;
    }

    .status-panel {
        background: #102b30;
        border: 1px solid #00a88f;
        padding: 15px;
        border-radius: 10px;
        color: #baffed;
    }
    </style>
    """, unsafe_allow_html=True)

    # -------------------------------------------------
    # MISSION STATUS
    # -------------------------------------------------

    st.markdown("""
    <div class="status-panel">
        <b>● RESEARCH SYSTEM STATUS: OPERATIONAL</b><br>
        <small>
        OFFLINE DATASET ANALYSIS |
        MACHINE LEARNING INFERENCE |
        SECURITY RESEARCH PROTOTYPE
        </small>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # -------------------------------------------------
    # SYSTEM OVERVIEW
    # -------------------------------------------------

    st.subheader("01 | SYSTEM OVERVIEW")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="command-card">
            <div class="command-label">TRAINED MODELS</div>
            <div class="command-value">04</div>
            <div class="command-small">Decision Tree + Random Forest</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="command-card">
            <div class="command-label">INPUT FEATURES</div>
            <div class="command-value">194</div>
            <div class="command-small">Processed network features</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="command-card">
            <div class="command-label">TRAINING RECORDS</div>
            <div class="command-value">175,341</div>
            <div class="command-small">UNSW-NB15 training dataset</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="command-card">
            <div class="command-label">TEST RECORDS</div>
            <div class="command-value">82,332</div>
            <div class="command-small">UNSW-NB15 testing dataset</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # -------------------------------------------------
    # SECURITY PERFORMANCE SNAPSHOT
    # -------------------------------------------------

    st.subheader("02 | SECURITY PERFORMANCE SNAPSHOT")

    p1, p2, p3, p4 = st.columns(4)

    with p1:
        st.metric(
            "TEST ACCURACY",
            "92.58%"
        )

    with p2:
        st.metric(
            "PRECISION",
            "97.37%"
        )

    with p3:
        st.metric(
            "ATTACK RECALL",
            "88.92%"
        )

    with p4:
        st.metric(
            "ADJUSTED FPR",
            "2.94%"
        )

    st.caption(
        "Metrics shown are from the binary Random Forest experiment "
        "using the selected 0.83 threshold on the test dataset."
    )

    st.divider()

    # -------------------------------------------------
    # NETWORK TRAFFIC DISTRIBUTION
    # -------------------------------------------------

    st.subheader("03 | NETWORK TRAFFIC INTELLIGENCE")

    traffic_left, traffic_right = st.columns([1.2, 1])

    with traffic_left:

        st.markdown("#### BINARY TRAFFIC DISTRIBUTION")

        if binary_distribution is not None:

            st.bar_chart(binary_distribution)

        else:
            st.info(
                "Binary traffic distribution is unavailable."
            )

    with traffic_right:

        st.markdown("#### THREAT CLASSIFICATION")

        threat_categories = [
            "Normal Traffic",
            "Generic",
            "Exploits",
            "Fuzzers",
            "DoS",
            "Reconnaissance",
            "Analysis",
            "Backdoor",
            "Shellcode",
            "Worms"
        ]

        for category in threat_categories:

            st.markdown(
                f'<div class="section-panel">● {category}</div>',
                unsafe_allow_html=True
            )

    st.divider()

    # -------------------------------------------------
    # MODEL INTELLIGENCE
    # -------------------------------------------------

    st.subheader("04 | MACHINE LEARNING INTELLIGENCE")

    if comparison is not None:

        if "Model" in comparison.columns:

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            metric_options = [
                c for c in [
                    "Accuracy",
                    "Precision",
                    "Recall",
                    "F1_Score"
                ]
                if c in comparison.columns
            ]

            if metric_options:

                selected_metric = st.selectbox(
                    "SELECT MODEL PERFORMANCE METRIC",
                    metric_options,
                    key="command_center_metric"
                )

                st.bar_chart(
                    comparison.set_index("Model")[
                        [selected_metric]
                    ]
                )

    else:
        st.warning(
            "Model comparison results are unavailable."
        )

    st.divider()

    # -------------------------------------------------
    # SYSTEM CAPABILITIES
    # -------------------------------------------------

    st.subheader("05 | SYSTEM CAPABILITIES")

    capability_left, capability_right = st.columns(2)

    with capability_left:

        st.markdown("#### DETECTION CAPABILITIES")

        capabilities = [
            "Binary Attack Classification",
            "Multi-Class Attack Classification",
            "Random Forest Detection",
            "Decision Tree Detection",
            "Network Traffic Analysis"
        ]

        for capability in capabilities:

            st.markdown(
                f'<div class="section-panel">'
                f'<span style="color:#00e5ff;">●</span> '
                f'{capability}</div>',
                unsafe_allow_html=True
            )

    with capability_right:

        st.markdown("#### INTELLIGENCE CAPABILITIES")

        intelligence = [
            "Explainable AI",
            "Feature Importance Analysis",
            "False Positive Optimization",
            "Threshold Analysis",
            "Detection Simulation"
        ]

        for item in intelligence:

            st.markdown(
                f'<div class="section-panel">'
                f'<span style="color:#00e5ff;">●</span> '
                f'{item}</div>',
                unsafe_allow_html=True
            )

    st.divider()

    # -------------------------------------------------
    # RESEARCH PIPELINE
    # -------------------------------------------------

    st.subheader("06 | AI RESEARCH PIPELINE")

    stages = [
        "01  Dataset Collection",
        "02  Data Preprocessing",
        "03  Feature Engineering",
        "04  Model Training",
        "05  Model Evaluation",
        "06  Explainable AI",
        "07  Threshold Optimization",
        "08  Detection Simulation"
    ]

    for stage in stages:

        st.markdown(
            f'<div class="section-panel">{stage} '
            f'<span style="float:right;color:#00e5a0;">'
            f'COMPLETED</span></div>',
            unsafe_allow_html=True
        )

    st.progress(
        1.0,
        text="RESEARCH PIPELINE IMPLEMENTATION"
    )

    st.divider()

    
    # -------------------------------------------------
    # 07 | ROTATING NETWORK THREAT RADAR
    # -------------------------------------------------

    st.subheader("07 | NETWORK THREAT RADAR")

    st.caption(
        "SIMULATED CYBER THREAT SCANNING | ROTATING RADAR"
    )

    import random
    import plotly.graph_objects as go

    random.seed(42)

    radar_col, status_col = st.columns([1.5, 1])

    with radar_col:

        fig = go.Figure()

        # RADAR CIRCLES
        for radius in [20, 40, 60, 80, 100]:

            fig.add_trace(go.Scatterpolar(
                r=[radius] * 361,
                theta=list(range(361)),
                mode="lines",
                line=dict(
                    color="rgba(0,190,255,0.30)",
                    width=1
                ),
                hoverinfo="skip",
                showlegend=False
            ))

        # RADAR CROSS LINES
        for angle in [0, 45, 90, 135]:

            fig.add_trace(go.Scatterpolar(
                r=[0, 100],
                theta=[angle, angle],
                mode="lines",
                line=dict(
                    color="rgba(0,190,255,0.20)",
                    width=1
                ),
                hoverinfo="skip",
                showlegend=False
            ))

        # TRAFFIC POINTS
        normal_r = []
        normal_theta = []

        suspicious_r = []
        suspicious_theta = []

        warning_r = []
        warning_theta = []

        for i in range(35):

            radius = random.uniform(15, 95)
            angle = random.uniform(0, 360)

            if i % 3 == 0:
                suspicious_r.append(radius)
                suspicious_theta.append(angle)

            elif i % 3 == 1:
                normal_r.append(radius)
                normal_theta.append(angle)

            else:
                warning_r.append(radius)
                warning_theta.append(angle)

        # NORMAL TRAFFIC
        fig.add_trace(go.Scatterpolar(
            r=normal_r,
            theta=normal_theta,
            mode="markers",
            name="Normal Traffic",
            marker=dict(
                color="#00E5A8",
                size=9
            )
        ))

        # SUSPICIOUS TRAFFIC
        fig.add_trace(go.Scatterpolar(
            r=suspicious_r,
            theta=suspicious_theta,
            mode="markers",
            name="Suspicious Traffic",
            marker=dict(
                color="#FF354F",
                size=11
            )
        ))

        # POTENTIAL THREATS
        fig.add_trace(go.Scatterpolar(
            r=warning_r,
            theta=warning_theta,
            mode="markers",
            name="Potential Threat",
            marker=dict(
                color="#FFB020",
                size=10
            )
        ))

        # INITIAL RADAR BEAM
        fig.add_trace(go.Scatterpolar(
            r=[0, 100],
            theta=[0, 0],
            mode="lines",
            line=dict(
                color="#00D9FF",
                width=4
            ),
            name="Radar Scan"
        ))

        # ANIMATION FRAMES
        frames = []

        for angle in range(0, 360, 10):

            frames.append(
                go.Frame(
                    data=[
                        go.Scatterpolar(
                            r=[0, 100],
                            theta=[angle, angle]
                        )
                    ],
                    traces=[12],
                    name=str(angle)
                )
            )

        fig.frames = frames

        # PLAY AND PAUSE CONTROLS
        fig.update_layout(
            updatemenus=[
                dict(
                    type="buttons",
                    showactive=False,
                    x=0.5,
                    y=-0.20,
                    xanchor="center",
                    buttons=[
                        dict(
                            label="▶ PLAY RADAR",
                            method="animate",
                            args=[
                                None,
                                {
                                    "frame": {
                                        "duration": 80,
                                        "redraw": True
                                    },
                                    "transition": {
                                        "duration": 0
                                    },
                                    "fromcurrent": True
                                }
                            ]
                        ),
                        dict(
                            label="⏸ PAUSE",
                            method="animate",
                            args=[
                                [None],
                                {
                                    "frame": {
                                        "duration": 0,
                                        "redraw": False
                                    },
                                    "mode": "immediate",
                                    "transition": {
                                        "duration": 0
                                    }
                                }
                            ]
                        )
                    ]
                )
            ],
            polar=dict(
                bgcolor="#061321",
                radialaxis=dict(
                    range=[0, 100],
                    showticklabels=False,
                    ticks="",
                    gridcolor="rgba(0,190,255,0.25)"
                ),
                angularaxis=dict(
                    direction="clockwise",
                    rotation=90,
                    showticklabels=False,
                    ticks="",
                    gridcolor="rgba(0,190,255,0.25)"
                )
            ),
            paper_bgcolor="#061321",
            font=dict(color="#DDF5FF"),
            height=500,
            margin=dict(
                l=30,
                r=30,
                t=30,
                b=75
            ),
            legend=dict(
                orientation="h",
                y=-0.12
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    with status_col:

        st.markdown("### RADAR CONTROL")

        st.success("● SIMULATION READY")

        st.metric(
            "TRAFFIC POINTS",
            "35"
        )

        st.metric(
            "NORMAL TRAFFIC",
            len(normal_r)
        )

        st.metric(
            "SUSPICIOUS TRAFFIC",
            len(suspicious_r)
        )

        st.metric(
            "POTENTIAL THREATS",
            len(warning_r)
        )

        st.markdown("---")

        st.markdown("### THREAT LEGEND")

        st.markdown("🟢 NORMAL TRAFFIC")
        st.markdown("🔴 SUSPICIOUS TRAFFIC")
        st.markdown("🟡 POTENTIAL THREAT")

    st.warning(
        "This radar uses simulated traffic points. "
        "It does not scan real networks or detect live attacks."
    )

    st.divider()


    # -------------------------------------------------
    # RECENT DETECTION ACTIVITY
    # -------------------------------------------------

    st.subheader("07 | RECENT DETECTION ACTIVITY")

    if "detection_history" in st.session_state:

        if len(st.session_state.detection_history) > 0:

            recent_records = st.session_state.detection_history[-5:]

            recent_records = list(reversed(recent_records))

            st.dataframe(
                recent_records,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Showing the latest five detection simulator records."
            )

        else:

            st.info(
                "No detection activity recorded yet. "
                "Use the Detection Simulator to generate records."
            )

    else:

        st.info(
            "Detection history is not available in this session."
        )

    st.divider()

    # -------------------------------------------------
    # SYSTEM INFORMATION
    # -------------------------------------------------

    st.subheader("08 | SYSTEM INFORMATION")

    st.markdown("""
    <div class="command-card">
        <div class="command-label">PROJECT</div>
        <div class="command-value" style="font-size:21px;">
            AI-BASED NETWORK INTRUSION DETECTION SYSTEM
        </div>
        <div class="command-small">
            Dataset: UNSW-NB15<br>
            Models: Random Forest and Decision Tree<br>
            Technology: Python | Scikit-learn | Streamlit<br>
            Intelligence: Machine Learning | Explainable AI
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "This is an offline research prototype using the UNSW-NB15 "
        "dataset. The system does not connect to or monitor live "
        "military or operational networks. Research pipeline status "
        "does not represent a live security deployment."
    )

    st.caption(
        "DEFENCE COMMAND CENTER | AI SECURITY RESEARCH PROTOTYPE"
    )


# =====================================================
# MODEL ANALYTICS
# =====================================================


#
# =====================================================
# ADVANCED THREAT INTELLIGENCE
# =====================================================

elif page == "Threat Intelligence":

    st.header("ADVANCED THREAT INTELLIGENCE")

    st.caption(
        "AI-powered attack analytics | UNSW-NB15 | "
        "Network threat intelligence"
    )

    dataset_path = os.path.join(
        "dataset",
        "UNSW_NB15_training-set.csv"
    )

    if not os.path.exists(dataset_path):

        st.error("UNSW-NB15 training dataset not found.")

    else:

        threat_df = pd.read_csv(dataset_path)

        st.success("THREAT INTELLIGENCE DATASET LOADED")

        # =================================================
        # DATA PREPARATION
        # =================================================

        attack_df = threat_df[
            threat_df["attack_cat"].notna()
        ].copy()

        attack_df["attack_cat"] = (
            attack_df["attack_cat"].astype(str).str.strip()
        )

        attack_distribution = (
            attack_df["attack_cat"]
            .value_counts()
            .sort_values(ascending=False)
        )

        total_records = len(threat_df)

        total_attacks = int(
            (threat_df["label"] == 1).sum()
        )

        total_normal = int(
            (threat_df["label"] == 0).sum()
        )

        most_common_attack = (
            attack_distribution.index[0]
            if len(attack_distribution) > 0
            else "N/A"
        )

        # =================================================
        # OVERVIEW METRICS
        # =================================================

        st.subheader("THREAT OVERVIEW")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("TOTAL RECORDS", f"{total_records:,}")
        c2.metric("ATTACK RECORDS", f"{total_attacks:,}")
        c3.metric("NORMAL RECORDS", f"{total_normal:,}")
        c4.metric("ATTACK CATEGORIES", len(attack_distribution))

        st.divider()

        # =================================================
        # ATTACK CATEGORY DISTRIBUTION
        # =================================================

        st.subheader("ATTACK CATEGORY DISTRIBUTION")

        if len(attack_distribution) > 0:

            col1, col2 = st.columns(2)

            with col1:

                selected_count = st.slider(
                    "SELECT TOP ATTACK CATEGORIES",
                    min_value=1,
                    max_value=len(attack_distribution),
                    value=min(10, len(attack_distribution))
                )

            with col2:

                st.metric(
                    "MOST FREQUENT ATTACK",
                    most_common_attack
                )

            category_chart = attack_distribution.head(
                selected_count
            )

            st.bar_chart(category_chart)

            st.dataframe(
                attack_distribution.rename(
                    "Records"
                ).reset_index().rename(
                    columns={"index": "Attack Category"}
                ),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("Attack category data not available.")

        st.divider()

        # =================================================
        # INTERACTIVE ATTACK CATEGORY ANALYSIS
        # =================================================

        st.subheader("INTERACTIVE ATTACK ANALYSIS")

        if len(attack_distribution) > 0:

            selected_attack = st.selectbox(
                "SELECT ATTACK CATEGORY",
                attack_distribution.index.tolist()
            )

            selected_attack_df = attack_df[
                attack_df["attack_cat"] == selected_attack
            ]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "SELECTED CATEGORY",
                selected_attack
            )

            col2.metric(
                "TOTAL RECORDS",
                f"{len(selected_attack_df):,}"
            )

            col3.metric(
                "DATASET SHARE",
                f"{len(selected_attack_df) / total_records * 100:.2f}%"
            )

            st.write("Selected attack category details:")

            detail_columns = [
                "proto",
                "service",
                "state",
                "dur",
                "spkts",
                "dpkts",
                "sbytes",
                "dbytes",
                "rate"
            ]

            available_detail_columns = [
                col for col in detail_columns
                if col in selected_attack_df.columns
            ]

            st.dataframe(
                selected_attack_df[
                    available_detail_columns
                ].head(100),
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # =================================================
        # PROTOCOL-WISE THREAT ANALYSIS
        # =================================================

        st.subheader("PROTOCOL-WISE THREAT ANALYSIS")

        if "proto" in threat_df.columns:

            protocol_data = threat_df.copy()

            protocol_data["proto"] = (
                protocol_data["proto"]
                .fillna("Unknown")
                .astype(str)
            )

            protocol_summary = (
                protocol_data.groupby("proto")
                .agg(
                    Total_Traffic=("label", "count"),
                    Attack_Count=("label", "sum")
                )
                .reset_index()
            )

            protocol_summary["Normal_Count"] = (
                protocol_summary["Total_Traffic"]
                - protocol_summary["Attack_Count"]
            )

            protocol_summary["Attack_Rate_Percent"] = (
                protocol_summary["Attack_Count"]
                / protocol_summary["Total_Traffic"] * 100
            ).round(2)

            protocol_summary = protocol_summary.sort_values(
                "Attack_Count",
                ascending=False
            )

            st.bar_chart(
                protocol_summary.set_index("proto")[
                    ["Attack_Count", "Normal_Count"]
                ]
            )

            st.dataframe(
                protocol_summary,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning("Protocol information unavailable.")

        st.divider()

        # =================================================
        # SEVERITY CLASSIFICATION
        # =================================================

        st.subheader("ATTACK SEVERITY CLASSIFICATION")

        st.caption(
            "Illustrative research risk tiers assigned by "
            "attack category. These are not official UNSW-NB15 "
            "severity labels."
        )

        severity_mapping = {
            "Generic": "HIGH",
            "Exploits": "HIGH",
            "Fuzzers": "MEDIUM",
            "DoS": "HIGH",
            "Reconnaissance": "MEDIUM",
            "Analysis": "MEDIUM",
            "Backdoor": "CRITICAL",
            "Shellcode": "CRITICAL",
            "Worms": "CRITICAL"
        }

        severity_df = attack_distribution.rename(
            "Records"
        ).reset_index()

        severity_df.columns = [
            "Attack Category",
            "Records"
        ]

        severity_df["Severity"] = (
            severity_df["Attack Category"]
            .map(severity_mapping)
            .fillna("UNCLASSIFIED")
        )

        severity_order = [
            "CRITICAL",
            "HIGH",
            "MEDIUM",
            "LOW",
            "UNCLASSIFIED"
        ]

        severity_summary = (
            severity_df.groupby("Severity")["Records"]
            .sum()
            .reindex(severity_order, fill_value=0)
        )

        st.bar_chart(severity_summary)

        st.dataframe(
            severity_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # =================================================
        # BINARY DETECTION RESULTS
        # =================================================

        st.subheader("FALSE POSITIVE REDUCTION ANALYSIS")

        if fp_data is not None:

            st.dataframe(
                fp_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "False positive comparison is unavailable."
            )

        # =================================================
        # RESEARCH NOTE
        # =================================================

        st.divider()

        st.info(
            "THREAT INTELLIGENCE STATUS: Dataset-based analysis. "
            "Severity tiers are illustrative research classifications. "
            "This module does not monitor live network traffic."
        )


# =====================================================
# ADVANCED EXPLAINABLE AI DASHBOARD
# =====================================================

elif page == "Explainable AI":

    st.header("EXPLAINABLE ARTIFICIAL INTELLIGENCE")

    st.caption(
        "Understanding AI decisions through Random Forest "
        "feature importance analysis"
    )

    if importance is not None:

        importance_df = importance.copy()

        if (
            "Feature" in importance_df.columns
            and "Importance" in importance_df.columns
        ):

            importance_df["Importance"] = pd.to_numeric(
                importance_df["Importance"],
                errors="coerce"
            )

            importance_df = importance_df.dropna(
                subset=["Importance"]
            )

            importance_df = importance_df.sort_values(
                "Importance",
                ascending=False
            ).reset_index(drop=True)

            total_features = len(importance_df)

            # =================================================
            # OVERVIEW
            # =================================================

            st.subheader("MODEL EXPLANATION OVERVIEW")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "TOTAL FEATURES",
                total_features
            )

            col2.metric(
                "TOP FEATURE",
                importance_df.iloc[0]["Feature"]
            )

            col3.metric(
                "TOP IMPORTANCE",
                f"{importance_df.iloc[0]['Importance'] * 100:.2f}%"
            )

            st.divider()

            # =================================================
            # TOP FEATURE ANALYSIS
            # =================================================

            st.subheader("FEATURE IMPORTANCE RANKING")

            max_features = min(15, total_features)

            top_n = st.slider(
                "SELECT NUMBER OF FEATURES",
                min_value=1,
                max_value=max_features,
                value=min(10, max_features)
            )

            top_features = importance_df.head(top_n).copy()

            st.bar_chart(
                top_features.set_index("Feature")[
                    ["Importance"]
                ],
                horizontal=True
            )

            st.dataframe(
                top_features,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            # =================================================
            # INTERACTIVE FEATURE EXPLORER
            # =================================================

            st.subheader("INTERACTIVE FEATURE EXPLORER")

            selected_feature = st.selectbox(
                "SELECT A NETWORK FEATURE",
                importance_df["Feature"].tolist()
            )

            feature_row = importance_df[
                importance_df["Feature"] == selected_feature
            ].iloc[0]

            feature_importance = float(
                feature_row["Importance"]
            )

            feature_rank = (
                importance_df.index[
                    importance_df["Feature"] == selected_feature
                ][0] + 1
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "SELECTED FEATURE",
                selected_feature
            )

            col2.metric(
                "FEATURE RANK",
                f"#{feature_rank}"
            )

            col3.metric(
                "IMPORTANCE SCORE",
                f"{feature_importance * 100:.3f}%"
            )

            st.progress(
                min(1.0, max(0.0, feature_importance))
            )

            st.write(
                f"**Feature:** {selected_feature}"
            )

            st.write(
                f"**Relative importance:** "
                f"{feature_importance * 100:.4f}%"
            )

            # =================================================
            # TOP 5 FEATURES
            # =================================================

            st.divider()

            st.subheader("TOP 5 MOST INFLUENTIAL FEATURES")

            top_five = importance_df.head(5).copy()

            for index, row in top_five.iterrows():

                st.write(
                    f"**{index + 1}. {row['Feature']}**"
                )

                st.progress(
                    float(row["Importance"])
                )

                st.caption(
                    f"Relative importance: "
                    f"{row['Importance'] * 100:.3f}%"
                )

            # =================================================
            # FEATURE IMPORTANCE DISTRIBUTION
            # =================================================

            st.divider()

            st.subheader("FEATURE IMPORTANCE DISTRIBUTION")

            distribution_df = pd.DataFrame({
                "Feature Group": ["Top 5 Features", "Remaining Features"],
                "Importance": [
                    top_five["Importance"].sum(),
                    importance_df["Importance"].sum()
                    - top_five["Importance"].sum()
                ]
            })

            st.bar_chart(
                distribution_df.set_index("Feature Group")
            )

            # =================================================
            # RESEARCH EXPLANATION
            # =================================================

            st.divider()

            st.subheader("AI EXPLANATION")

            st.info(
                "The Random Forest model calculates feature importance "
                "based on how much each feature contributes to reducing "
                "impurity across its decision trees."
            )

            st.warning(
                "Feature importance indicates global model influence. "
                "It does not prove causation and does not explain the "
                "reason for an individual prediction. Individual "
                "explanations can be added using SHAP."
            )

        else:

            st.error(
                "Feature importance file must contain "
                "'Feature' and 'Importance' columns."
            )

    else:

        st.error(
            "feature_importance.csv not found. "
            "Run src/explain_model.py first."
        )


# =====================================================
# ADVANCED FALSE POSITIVE CONTROL
# =====================================================

elif page == "False Positive Control":

    st.header("FALSE POSITIVE CONTROL CENTER")

    st.caption(
        "AI-POWERED THRESHOLD OPTIMIZATION | "
        "FALSE ALARM ANALYSIS | ATTACK DETECTION"
    )

    st.markdown("---")

    st.info(
        "This module compares the default classification threshold "
        "with the experimentally selected threshold of 0.83."
    )

    # -------------------------------------------------
    # EXPERIMENTAL RESULTS
    # -------------------------------------------------

    default_results = {
        "Threshold": 0.50,
        "Accuracy": 88.76,
        "Precision": 84.17,
        "Recall": 98.03,
        "F1 Score": 90.57,
        "FPR": 22.59,
        "True Negatives": 28642,
        "False Positives": 8358,
        "False Negatives": 894,
        "True Positives": 44438
    }

    adjusted_results = {
        "Threshold": 0.83,
        "Accuracy": 92.58,
        "Precision": 97.37,
        "Recall": 88.92,
        "F1 Score": 92.95,
        "FPR": 2.94,
        "True Negatives": 35913,
        "False Positives": 1087,
        "False Negatives": 5023,
        "True Positives": 40309
    }

    # -------------------------------------------------
    # THRESHOLD SELECTOR
    # -------------------------------------------------

    st.subheader("01 | INTERACTIVE THRESHOLD CONTROL")

    selected_threshold = st.slider(
        "ADJUST CLASSIFICATION THRESHOLD",
        min_value=0.50,
        max_value=0.99,
        value=0.83,
        step=0.01
    )

    st.metric(
        "SELECTED THRESHOLD",
        f"{selected_threshold:.2f}"
    )

    st.caption(
        "The comparison below uses the measured results "
        "from the 0.50 and 0.83 experiments. Moving this slider "
        "does not retrain the model or recalculate test results."
    )

    st.markdown("---")

    # -------------------------------------------------
    # FALSE POSITIVE REDUCTION
    # -------------------------------------------------

    st.subheader("02 | FALSE POSITIVE REDUCTION")

    fpr_reduction = (
        (default_results["FPR"] - adjusted_results["FPR"])
        / default_results["FPR"]
    ) * 100

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "DEFAULT FPR",
            f'{default_results["FPR"]:.2f}%'
        )

    with col2:
        st.metric(
            "ADJUSTED FPR",
            f'{adjusted_results["FPR"]:.2f}%',
            delta=f'-{fpr_reduction:.2f}% relative',
            delta_color="normal"
        )

    with col3:
        st.metric(
            "FALSE POSITIVE REDUCTION",
            f"{fpr_reduction:.2f}%"
        )

    st.markdown("---")

    # -------------------------------------------------
    # MODEL PERFORMANCE COMPARISON
    # -------------------------------------------------

    st.subheader("03 | MODEL PERFORMANCE COMPARISON")

    comparison_data = {
        "Metric": [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score",
            "False Positive Rate"
        ],
        "Default Threshold (0.50)": [
            default_results["Accuracy"],
            default_results["Precision"],
            default_results["Recall"],
            default_results["F1 Score"],
            default_results["FPR"]
        ],
        "Adjusted Threshold (0.83)": [
            adjusted_results["Accuracy"],
            adjusted_results["Precision"],
            adjusted_results["Recall"],
            adjusted_results["F1 Score"],
            adjusted_results["FPR"]
        ]
    }

    comparison_df = pd.DataFrame(comparison_data)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    chart_df = comparison_df.set_index("Metric")

    st.bar_chart(chart_df)

    st.markdown("---")

    # -------------------------------------------------
    # CONFUSION MATRIX COUNTS
    # -------------------------------------------------

    st.subheader("04 | ATTACK DETECTION ANALYSIS")

    count_col1, count_col2 = st.columns(2)

    with count_col1:

        st.markdown("### DEFAULT THRESHOLD - 0.50")

        st.metric(
            "TRUE POSITIVES",
            f'{default_results["True Positives"]:,}'
        )

        st.metric(
            "FALSE POSITIVES",
            f'{default_results["False Positives"]:,}'
        )

        st.metric(
            "MISSED ATTACKS",
            f'{default_results["False Negatives"]:,}'
        )

        st.metric(
            "TRUE NEGATIVES",
            f'{default_results["True Negatives"]:,}'
        )

    with count_col2:

        st.markdown("### ADJUSTED THRESHOLD - 0.83")

        st.metric(
            "TRUE POSITIVES",
            f'{adjusted_results["True Positives"]:,}'
        )

        st.metric(
            "FALSE POSITIVES",
            f'{adjusted_results["False Positives"]:,}'
        )

        st.metric(
            "MISSED ATTACKS",
            f'{adjusted_results["False Negatives"]:,}'
        )

        st.metric(
            "TRUE NEGATIVES",
            f'{adjusted_results["True Negatives"]:,}'
        )

    st.markdown("---")

    # -------------------------------------------------
    # ATTACK DETECTION VS MISSED ATTACKS
    # -------------------------------------------------

    st.subheader("05 | DETECTION VS MISSED ATTACKS")

    detection_data = pd.DataFrame({
        "Result": [
            "Detected Attacks",
            "Missed Attacks"
        ],
        "Default (0.50)": [
            default_results["True Positives"],
            default_results["False Negatives"]
        ],
        "Adjusted (0.83)": [
            adjusted_results["True Positives"],
            adjusted_results["False Negatives"]
        ]
    })

    st.bar_chart(
        detection_data.set_index("Result")
    )

    st.markdown("---")

    # -------------------------------------------------
    # THRESHOLD EXPERIMENT DATA
    # -------------------------------------------------

    st.subheader("06 | COMPLETE THRESHOLD EXPERIMENT")

    if threshold_data is not None:

        if not threshold_data.empty:

            st.dataframe(
                threshold_data,
                use_container_width=True,
                hide_index=True
            )

            threshold_columns = [
                c for c in threshold_data.columns
                if "threshold" in c.lower()
            ]

            if threshold_columns:

                threshold_col = threshold_columns[0]

                numeric_data = threshold_data.copy()

                numeric_data[threshold_col] = pd.to_numeric(
                    numeric_data[threshold_col],
                    errors="coerce"
                )

                numeric_data = numeric_data.dropna(
                    subset=[threshold_col]
                )

                numeric_columns = numeric_data.select_dtypes(
                    include="number"
                ).columns.tolist()

                chart_columns = [
                    c for c in numeric_columns
                    if c != threshold_col
                ]

                if chart_columns:

                    chart_options = st.multiselect(
                        "SELECT METRICS FOR THRESHOLD ANALYSIS",
                        options=chart_columns,
                        default=chart_columns[:2]
                    )

                    if chart_options:

                        threshold_chart = numeric_data.set_index(
                            threshold_col
                        )[chart_options]

                        st.line_chart(threshold_chart)

        else:
            st.warning("Threshold experiment file is empty.")

    else:
        st.warning(
            "Threshold experiment data is not available."
        )

    st.markdown("---")

    # -------------------------------------------------
    # SECURITY INSIGHT
    # -------------------------------------------------

    st.subheader("07 | SECURITY ANALYSIS")

    st.success(
        f"The adjusted threshold reduced the test-set false "
        f"positive rate from {default_results['FPR']:.2f}% "
        f"to {adjusted_results['FPR']:.2f}%."
    )

    st.warning(
        f"However, missed attacks increased from "
        f"{default_results['False Negatives']:,} to "
        f"{adjusted_results['False Negatives']:,}. "
        "A lower false alarm rate does not automatically mean "
        "better security."
    )

    st.info(
        "The threshold of 0.83 was selected using validation data. "
        "The results displayed here are measured on the official "
        "test dataset. Threshold selection must balance false alarms "
        "against missed attacks."
    )

    st.caption(
        "RESEARCH PROTOTYPE | OFFLINE UNSW-NB15 DATASET | "
        "NOT LIVE NETWORK MONITORING"
    )



# =====================================================
# DETECTION SIMULATOR - ADVANCED CYBER COMMAND UI
# =====================================================

# =====================================================
# DETECTION HISTORY SESSION STORAGE
# =====================================================

if "detection_history" not in st.session_state:
    st.session_state.detection_history = []

elif page == "Detection Simulator":

    st.header("NETWORK DETECTION SIMULATOR")

    st.caption(
        "AI-based network traffic classification | "
        "Random Forest | UNSW-NB15"
    )

    model_path = os.path.join(
        "models", "random_forest_binary_threshold.pkl"
    )

    preprocessor_path = os.path.join(
        "models", "preprocessor.pkl"
    )

    dataset_path = os.path.join(
        "dataset", "UNSW_NB15_testing-set.csv"
    )

    if not os.path.exists(model_path):
        st.error("Random Forest threshold model not found.")

    elif not os.path.exists(preprocessor_path):
        st.error("Preprocessor file not found.")

    elif not os.path.exists(dataset_path):
        st.error("UNSW-NB15 testing dataset not found.")

    else:

        saved = joblib.load(model_path)

        if isinstance(saved, dict):
            model = saved.get("model")
            threshold = saved.get("threshold", 0.83)
        else:
            model = saved
            threshold = 0.83

        preprocessor = joblib.load(preprocessor_path)
        test_df = pd.read_csv(dataset_path)

        st.success(
            "AI MODEL ONLINE | PREPROCESSOR READY | DATASET LOADED"
        )

        # MODEL STATUS
        st.subheader("SYSTEM CONFIGURATION")

        c1, c2, c3 = st.columns(3)

        c1.metric("MODEL", "RANDOM FOREST")
        c2.metric("DECISION THRESHOLD", f"{threshold:.2f}")
        c3.metric("TEST SAMPLES", f"{len(test_df):,}")

        st.divider()

        # SAMPLE SELECTION
        st.subheader("NETWORK TRAFFIC INPUT")

        sample_index = st.slider(
            "Select Network Traffic Sample",
            min_value=0,
            max_value=len(test_df) - 1,
            value=0
        )

        sample = test_df.iloc[[sample_index]].copy()

        actual_label = int(sample["label"].iloc[0])

        X_raw = sample.drop(
            columns=["id", "label", "attack_cat"],
            errors="ignore"
        )

        X_processed = preprocessor.transform(X_raw)

        probabilities = model.predict_proba(X_processed)[0]

        attack_class_index = list(model.classes_).index(1)

        attack_probability = float(
            probabilities[attack_class_index]
        )

        normal_probability = 1 - attack_probability

        prediction = (
            1 if attack_probability >= threshold else 0
        )

        prediction_text = (
            "ATTACK DETECTED"
            if prediction == 1
            else "NORMAL TRAFFIC"
        )

        actual_text = (
            "ATTACK" if actual_label == 1 else "NORMAL"
        )

        predicted_text = (
            "ATTACK" if prediction == 1 else "NORMAL"
        )

        correct = prediction == actual_label
        
        # SAVE DETECTION HISTORY
        history_record = {
            "Sample ID": sample_index,
            "Actual Result": actual_text,
            "AI Prediction": predicted_text,
            "Attack Probability (%)": round(
                attack_probability * 100, 2
            ),
            "Verification": "CORRECT" if correct else "INCORRECT"
        }

        # Avoid duplicate records during Streamlit reruns
        if (
            len(st.session_state.detection_history) == 0
            or st.session_state.detection_history[-1]["Sample ID"] != sample_index
        ):
            st.session_state.detection_history.append(
                history_record
            )

        # THREAT STATUS
        st.divider()
        st.subheader("LIVE ANALYSIS RESULT")

        if prediction == 1:

            st.markdown(
                """
                <div style="
                    background:linear-gradient(90deg,#4a1018,#180b12);
                    border:1px solid #ff354d;
                    border-radius:12px;
                    padding:22px;
                    text-align:center;
                ">
                    <h1 style="color:#ff5268;margin:0;">
                        🚨 ATTACK DETECTED
                    </h1>
                    <p style="color:#ffffff;margin-bottom:0;">
                        Suspicious network traffic identified by AI model
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                """
                <div style="
                    background:linear-gradient(90deg,#103c2a,#09251d);
                    border:1px solid #20d98b;
                    border-radius:12px;
                    padding:22px;
                    text-align:center;
                ">
                    <h1 style="color:#42f5a1;margin:0;">
                        🟢 NORMAL TRAFFIC
                    </h1>
                    <p style="color:#ffffff;margin-bottom:0;">
                        No attack detected at the selected threshold
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        # PROBABILITY METRICS
        col1, col2 = st.columns(2)

        col1.metric(
            "ATTACK PROBABILITY",
            f"{attack_probability * 100:.2f}%"
        )

        col2.metric(
            "NORMAL PROBABILITY",
            f"{normal_probability * 100:.2f}%"
        )

        # PROBABILITY GAUGE
        st.subheader("THREAT PROBABILITY GAUGE")

        st.progress(attack_probability)

        st.caption(
            f"Attack probability: {attack_probability * 100:.2f}%"
        )

        # PROBABILITY CHART
        st.subheader("PROBABILITY DISTRIBUTION")

        probability_df = pd.DataFrame({
            "Traffic Class": ["NORMAL", "ATTACK"],
            "Probability (%)": [
                normal_probability * 100,
                attack_probability * 100
            ]
        })

        st.bar_chart(
            probability_df.set_index("Traffic Class")
        )

        # VERIFICATION
        st.divider()

        st.subheader("AI PREDICTION VERIFICATION")

        c1, c2, c3 = st.columns(3)

        c1.metric("ACTUAL LABEL", actual_text)
        c2.metric("AI PREDICTION", predicted_text)

        if correct:
            c3.metric("VERIFICATION", "CORRECT")
            st.success(
                "AI prediction matches the actual dataset label."
            )
        else:
            c3.metric("VERIFICATION", "INCORRECT")
            st.warning(
                "AI prediction differs from the actual dataset label."
            )

        # NETWORK DETAILS
        st.divider()

        st.subheader("NETWORK TRAFFIC INTELLIGENCE")

        display_columns = [
            "proto", "service", "state", "dur",
            "spkts", "dpkts", "sbytes", "dbytes",
            "rate", "attack_cat"
        ]

        available_columns = [
            col for col in display_columns
            if col in sample.columns
        ]

        st.dataframe(
            sample[available_columns].reset_index(drop=True),
            use_container_width=True
        )

        # TECHNICAL DETAILS
        with st.expander("VIEW MODEL ANALYSIS DETAILS"):

            st.write("**Selected sample ID:**", sample_index)
            st.write("**Decision threshold:**", threshold)
            st.write("**Predicted class:**", predicted_text)
            st.write("**Actual class:**", actual_text)
            st.write(
                "**Attack probability:**",
                f"{attack_probability * 100:.4f}%"
            )
        
        # =====================================================
        # DETECTION HISTORY & THREAT ANALYTICS
        # =====================================================

        st.divider()

        st.header("DETECTION HISTORY & THREAT ANALYTICS")

        history = st.session_state.detection_history

        if history:

            history_df = pd.DataFrame(history)

            total = len(history_df)

            attack_count = (
                history_df["AI Prediction"] == "ATTACK"
            ).sum()

            normal_count = (
                history_df["AI Prediction"] == "NORMAL"
            ).sum()

            correct_count = (
                history_df["Verification"] == "CORRECT"
            ).sum()

            incorrect_count = (
                history_df["Verification"] == "INCORRECT"
            ).sum()

            # SUMMARY METRICS
            c1, c2, c3, c4 = st.columns(4)

            c1.metric("TOTAL ANALYZED", total)
            c2.metric("ATTACKS DETECTED", int(attack_count))
            c3.metric("NORMAL TRAFFIC", int(normal_count))
            c4.metric("ACCURACY CHECKS", f"{correct_count}/{total}")

            # THREAT DISTRIBUTION
            st.subheader("THREAT DISTRIBUTION")

            threat_df = pd.DataFrame({
                "Category": ["Attack", "Normal"],
                "Count": [int(attack_count), int(normal_count)]
            })

            col1, col2 = st.columns(2)

            with col1:
                st.bar_chart(
                    threat_df.set_index("Category")
                )

            with col2:
                verification_df = pd.DataFrame({
                    "Verification": ["Correct", "Incorrect"],
                    "Count": [
                        int(correct_count),
                        int(incorrect_count)
                    ]
                })

                st.bar_chart(
                    verification_df.set_index("Verification")
                )

            # DETECTION HISTORY TABLE
            st.subheader("RECENT DETECTION RECORDS")

            st.dataframe(
                history_df.iloc[::-1],
                use_container_width=True,
                hide_index=True
            )

            # CLEAR HISTORY
            if st.button("CLEAR DETECTION HISTORY"):
                st.session_state.detection_history = []
                st.rerun()

        else:

            st.info(
                "No detection records available. "
                "Analyze network traffic samples to build history."
            )

        st.caption(
            "Research prototype | Offline UNSW-NB15 test dataset | "
            "Not connected to live defence networks."
        )

# =====================================================
# LIVE NETWORK MONITORING
# =====================================================

elif page == "Live Network Monitoring":

    st.header("LIVE NETWORK MONITORING")

    st.caption(
        "PASSIVE PACKET CAPTURE | NETWORK FLOW ANALYSIS | "
        "RULE-BASED SECURITY ALERTS"
    )

    st.warning(
        "This module monitors traffic involving this computer only. "
        "Use it only on devices and networks you are authorized to monitor. "
        "Alerts are heuristic indicators, not confirmed attacks. "
        "This module does not use the offline AI model for live predictions."
    )

    st.divider()

    st.subheader("MONITORING CONFIGURATION")

    col1, col2 = st.columns(2)

    with col1:
        capture_duration = st.selectbox(
            "CAPTURE DURATION",
            [10, 15, 30, 60],
            index=1,
            format_func=lambda seconds: f"{seconds} seconds"
        )

    with col2:
        st.metric("MONITORING MODE", "PASSIVE")

    st.divider()

    if st.button(
        "START LIVE MONITORING",
        type="primary",
        use_container_width=True
    ):

        try:

            with st.spinner(
                f"Capturing your computer's network traffic for "
                f"{capture_duration} seconds..."
            ):

                result = capture_live_traffic(
                    duration=capture_duration
                )

                alerts = detect_suspicious_activity(
                    result["flows"]
                )

            st.session_state.live_monitor_result = result
            st.session_state.live_monitor_alerts = alerts

            st.success("NETWORK CAPTURE COMPLETED")

        except Exception as error:

            st.error(
                f"Network capture failed: {error}"
            )

            st.info(
                "Check that Npcap is running and that the application "
                "has the required packet-capture permissions."
            )

    if "live_monitor_result" in st.session_state:

        result = st.session_state.live_monitor_result
        alerts = st.session_state.live_monitor_alerts

        flows = result["flows"]

        st.divider()

        st.subheader("LIVE CAPTURE SUMMARY")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "PACKETS CAPTURED",
            f"{result['total_packets']:,}"
        )

        col2.metric(
            "UNIQUE FLOWS",
            len(flows)
        )

        col3.metric(
            "SECURITY ALERTS",
            len(alerts)
        )

        col4.metric(
            "CAPTURE DURATION",
            f"{result['duration']} sec"
        )

        st.caption(
            f"Local IP address: {result['local_ip']}"
        )

        st.divider()

        # NETWORK FLOW TABLE

        st.subheader("NETWORK FLOW ANALYSIS")

        if flows:

            flow_records = []

            for key, data in flows.items():

                source, destination, protocol = key

                flow_records.append({
                    "Source IP": source,
                    "Destination IP": destination,
                    "Protocol": protocol,
                    "Packets": data["packets"],
                    "Bytes": data["bytes"],
                    "First Seen": datetime.fromtimestamp(
                        data["first_seen"]
                    ).strftime("%H:%M:%S"),
                    "Last Seen": datetime.fromtimestamp(
                        data["last_seen"]
                    ).strftime("%H:%M:%S")
                })

            flow_df = pd.DataFrame(flow_records)

            flow_df = flow_df.sort_values(
                "Packets",
                ascending=False
            )

            st.dataframe(
                flow_df,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("PROTOCOL DISTRIBUTION")

            protocol_summary = (
                flow_df.groupby("Protocol")["Packets"]
                .sum()
                .reset_index()
            )

            st.bar_chart(
                protocol_summary.set_index("Protocol")
            )

        else:

            st.info(
                "No IPv4 traffic was captured during this session."
            )

        st.divider()

        # SECURITY ALERTS

        st.subheader("SECURITY ALERT CENTER")

        if alerts:

            alert_df = pd.DataFrame(alerts)

            st.warning(
                f"{len(alerts)} rule-based alert(s) triggered. "
                "Investigate before treating them as security incidents."
            )

            st.dataframe(
                alert_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "No rule-based alerts triggered during this capture."
            )

        st.divider()

        st.caption(
            "LIVE TELEMETRY PROTOTYPE | PASSIVE CAPTURE | "
            "RULE-BASED ALERTS | NOT LIVE AI CLASSIFICATION"
        )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("### 🛡️ CYBER DEFENCE COMMAND")

st.caption(
    "AI-POWERED NETWORK INTRUSION DETECTION SYSTEM"
)

st.caption(
    "DEFENCE-INSPIRED OFFLINE RESEARCH PROTOTYPE"
)