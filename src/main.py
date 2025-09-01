import pandas as pd
import streamlit as st
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium

def main():
    st.title("Ireland House Properties Dashboard - Dublin")
    col1, col2 = st.columns(2)

    with col1:
        st.header("Gráfico")
        st.line_chart([1, 2, 3, 4])

    with col2:
        st.header("Tabela")
        st.dataframe({"A": [1, 2], "B": [3, 4]})
    # lê o CSV
    df = pd.read_csv("data/daft_housing_data.csv")

    # Remove linhas com NaN em Latitude/Longitude e Price
    df_clean = df.dropna(subset=['Latitude', 'Longitude', 'Price']).copy()
    df_clean['Price'] = pd.to_numeric(df_clean['Price'], errors='coerce')
    df_clean = df_clean.dropna(subset=['Price'])

    # Filtrar apenas Dublin
    df_dublin = df_clean[df_clean['County'] == 'Dublin'].copy()

    # Slider para filtrar preço
    min_price = int(df_dublin['Price'].min())
    max_price = int(df_dublin['Price'].max())
    with st.sidebar:
       price_range = st.slider(
            "Filtrar por preço (€)",
            min_value=min_price,
            max_value=max_price,
            value=(min_price, max_price)
        )
    # Filtra o dataframe pelo slider
    df_filtered = df_dublin[
        (df_dublin['Price'] >= price_range[0]) &
        (df_dublin['Price'] <= price_range[1])
    ].copy()

    st.subheader(f"Mostrando {len(df_filtered)} propriedades na faixa de preço selecionada")
    st.dataframe(df_filtered)

    # Criar mapa centralizado em Dublin
    main_map = folium.Map(location=[53.35, -6.26], zoom_start=12)

    # Adicionar marcadores com MarkerCluster individualmente
    marker_cluster = MarkerCluster().add_to(main_map)
    for idx, row in df_filtered.iterrows():
        folium.Marker(
            location=[row['Latitude'], row['Longitude']],
            popup=f"{row['Title']} - €{row['Price']}"
        ).add_to(marker_cluster)

    # Renderizar mapa no Streamlit
    st_data = st_folium(main_map, width=700, height=500)

if __name__ == "__main__":
    main()
