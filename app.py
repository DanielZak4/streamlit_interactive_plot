import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px


class StreamlitPlot:
    def __init__(self):
        st.title("Interactive Streamlit App")
        self.random_plot_data = self.generate_random_data()
        st.session_state.ele_df = pd.read_csv(r'C:\Users\danie\streamlit_interactive_plot\data\synthetic_elevation_data.csv')
        st.session_state.sug_data = pd.read_csv(r'C:\Users\danie\streamlit_interactive_plot\data\synthetic_suggestions_data.csv')
        self.init_sidebar()

    def line_plot(self):
        fig = px.line(self.random_plot_data, x=self.random_plot_data.index, y=self.random_plot_data.columns)
        return fig

    def generate_random_data(self):
        return pd.DataFrame(
            np.random.randn(100, 3),
            columns=['a', 'b', 'c']
        )

    def init_sidebar(self):
        st.sidebar.title("Sidebar Controls")
        with st.sidebar.form("my_form"):
            st.session_state.name = st.text_input("Enter your name:")
            st.form_submit_button("Submit", on_click=self.init_tabs)

    @st.fragment
    def init_tabs(self):
        tab1, tab2 = st.tabs(["random_plot", "interactive_plots"])
        with tab1:
            fig = self.line_plot()
            st.plotly_chart(fig)
        with tab2:
            left, right = st.columns([1.1, 2])

            # -------------------------
            # DATA EDITOR (ID SELECTION)
            # -------------------------
            types = ["a", "b", "c", "d", "e", "f"]
            with left:
                st.subheader("Select IDs")
                st.session_state.sug_data['selected'] = False
                st.session_state.sug_data = st.data_editor(
                    st.session_state.sug_data,
                    key="editor",
                    hide_index=True,
                    use_container_width=True,
                    column_config={
                        "selected": st.column_config.CheckboxColumn(
                            "Show",
                            default=False
                        ),
                        "type_suggestion": st.column_config.MultiselectColumn(
                            "Type",
                            options=types,
                            default=st.session_state.sug_data["type_suggestion"],
                            accept_new_options=True,  # user can type free text
                        )
                    }
                )

                selected_ids = (
                    st.session_state.sug_data
                    .loc[lambda d: d["selected"], "id"]
                    .tolist()
                )

                st.caption(f"Selected rows: {len(selected_ids)}")

            # -------------------------
            # PLOT CONTROLS + CHART
            # -------------------------
            with right:
                st.subheader("Plot")

                numeric_cols = [c for c in st.session_state.sug_data.columns if c != "id"]

                x_col = st.selectbox("X axis", numeric_cols, index=0)
                y_col = st.selectbox("Y axis", numeric_cols, index=1)

                plot_df = st.session_state.sug_data[st.session_state.sug_data["id"].isin(selected_ids)]

                if plot_df.empty:
                    st.info("Select rows from the table to display data")
                else:
                    fig = px.line(
                        plot_df,
                        x=x_col,
                        y=y_col,
                        hover_data=["id"],
                    )
                    st.plotly_chart(fig, use_container_width=True)

def main():
    StreamlitPlot()

if __name__ == "__main__":
    main()