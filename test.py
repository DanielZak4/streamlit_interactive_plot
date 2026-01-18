import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(layout="wide")
st.title("Interactive Data Editor → Plotly Chart")

# --------------------------------------------------
# SAMPLE DATA
# --------------------------------------------------
@st.cache_data
def load_data():
    np.random.seed(0)

    df_editor = pd.DataFrame({
        "id": range(1, 21),
        "name": [f"item_{i}" for i in range(1, 21)],
    })
    df_editor.insert(0, "selected", False)

    df_plot = pd.DataFrame({
        "id": df_editor["id"],
        "distance": np.linspace(1000, 2000, 20),
        "height": np.linspace(200, 800, 20) + np.random.normal(0, 30, 20),
        "ratio": np.linspace(1000, 2000, 20) /
                 (np.linspace(200, 800, 20) + np.random.normal(0, 30, 20)),
    })

    return df_editor, df_plot


df_editor, df_plot = load_data()

# --------------------------------------------------
# PERSIST EDITOR STATE
# --------------------------------------------------
if "editor_df" not in st.session_state:
    st.session_state.editor_df = df_editor.copy()

# --------------------------------------------------
# LAYOUT
# --------------------------------------------------
left, right = st.columns([1.1, 2])

# -------------------------
# DATA EDITOR (ID SELECTION)
# -------------------------
with left:
    st.subheader("Select IDs")

    st.session_state.editor_df = st.data_editor(
        st.session_state.editor_df,
        key="editor",
        hide_index=True,
        use_container_width=True,
        column_config={
            "selected": st.column_config.CheckboxColumn(
                "Show",
                default=False
            )
        }
    )

    selected_ids = (
        st.session_state.editor_df
        .loc[lambda d: d["selected"], "id"]
        .tolist()
    )

    st.caption(f"Selected rows: {len(selected_ids)}")

# -------------------------
# PLOT CONTROLS + CHART
# -------------------------
with right:
    st.subheader("Plot")

    numeric_cols = [c for c in df_plot.columns if c != "id"]

    x_col = st.selectbox("X axis", numeric_cols, index=0)
    y_col = st.selectbox("Y axis", numeric_cols, index=1)

    plot_df = df_plot[df_plot["id"].isin(selected_ids)]

    if plot_df.empty:
        st.info("Select rows from the table to display data")
    else:
        fig = px.scatter(
            plot_df,
            x=x_col,
            y=y_col,
            hover_data=["id"],
        )
        st.plotly_chart(fig, use_container_width=True)
