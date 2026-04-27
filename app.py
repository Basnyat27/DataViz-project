import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(layout='wide')

# ---------------------------
df = pd.read_csv(r"H:\DALearning\PythonCodes\PythonLearning\Plotly\india-data-viz-mini-project\india.csv")

list_of_states = list(df['State'].unique())
list_of_states.insert(0, 'Overall India')

# ---------------------------

st.sidebar.title("India ko Data Viz")

# ---------------------------

selected_state = st.sidebar.selectbox("Select a state", list_of_states)
primary = st.sidebar.selectbox("Select primary parameter", sorted(df.columns[5:]))
secondary = st.sidebar.selectbox("Select secondary parameter", sorted(df.columns[5:]))

# -----------------------------

plot = st.sidebar.button('Plot Graph')

if plot:
    st.text("Size represents primary parameter")
    st.text("Color represents secondary parameter")

    if selected_state == 'Overall India':
        # Plot for India
        fig = px.scatter_map(df, lat='Latitude', lon='Longitude', size=primary, color=secondary, zoom=3, size_max=35, 
                                hover_name='District', map_style='carto-positron', color_continuous_scale='Viridis')

        st.plotly_chart(fig, width='stretch', height=680)   # use_container_width=True
    else:
        # Plot for state
        state_df = df[df['State'] == selected_state]

        fig = px.scatter_map(state_df, lat='Latitude', lon='Longitude', size=primary, color=secondary, zoom=6, size_max=35, 
                                hover_name='District', map_style='carto-positron', color_continuous_scale='Viridis')

        st.plotly_chart(fig, width='stretch', height=680)