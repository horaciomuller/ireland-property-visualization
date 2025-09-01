import pandas as pd
import folium
import plotly.figure_factory as ff
import streamlit as st
import plotly.express as px
from numpy.random import default_rng as rng
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium
from scipy.ndimage import map_coordinates


def main():

    col1,col2 = st.columns(2)

    df = pd.read_csv("data/daft_housing_data.csv")
    df["Price"] = pd.to_numeric(df["Price"].replace('[€,]', '', regex=True), errors='coerce')
    df = df.dropna(subset=["Price"])

    df["Floor Area (m2)"] = pd.to_numeric(df["Floor Area (m2)"], errors='coerce')
    df = df.dropna(subset=["Floor Area (m2)"])
    df.columns = df.columns.str.strip()

    with col1:
        st.title("Property Analysis Ireland 👋")

    with col2:
        st.markdown(
         """
         <h2 style='text-align: center; font-size:26px; '>
            Property Analysis Ireland 👋 - 
            <a href="https://github.com/horaciomuller/ireland-property-visualization" target="_blank">GitHub Repo</a>
             </h2>
        """,
        unsafe_allow_html=True
        )

    st.markdown(
        """
        <p style='text-align: center; font-size:16px;'>
        Explore Ireland's housing market with an interactive dashboard. Filter properties by price, view detailed information, and visualize locations on an interactive map.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.subheader("Analysing the precing history of Dublin houses")
    col3, col4 = st.columns(2)

    with col3:
        st.badge("Houses per county", icon=":material/check:", color = "green")
        df_grouped = df.groupby("County")["Price"].mean().reset_index()

        fig = px.line(
        df_grouped,
        x="County",
        y="Price",
        color_discrete_sequence=["#a8e6cf"]
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        It looks like you've read a grand total of 200 books with 117 authors, with Evan Currie being your most read author! 
        That's awesome. Here's what your reading habits look like since you've started using Goodreads.
        """)

    with col4:
        st.markdown(
            ":violet-badge[:material/star: Average floor area per county]",
        )
        df_grouped_by_area = df.groupby("County")["Floor Area (m2)"].mean().reset_index()

        fig = px.bar(
            df_grouped_by_area,
            x="County",
            y="Floor Area (m2)",
            color_discrete_sequence=["#a8e6cf"]
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
               It looks like you've read a grand total of 200 books with 117 authors, with Evan Currie being your most read author! 
               That's awesome. Here's what your reading habits look like since you've started using Goodreads.
               """)

    st.dataframe(df)


    st.header("Map Visualization for housing offer")
    col5, col6 = st.columns(2)

    with col5:
        map_coordinates = list(zip(df.Latitude, df.Longitude))

        map_visualization = folium.Map(location=[53.8, -7.1], zoom_start=7.2)

        # Passa locations como argumento nomeado
        map_cluster = MarkerCluster(locations=map_coordinates)
        map_visualization.add_child(map_cluster)


    st_folium(map_visualization, width=1000, height=800)

if __name__ == "__main__":
     main()
