import streamlit as st
import folium
from streamlit_folium import st_folium

def initialize_geo_app():
    st.set_page_config(page_title="Geospatial Lab 22", layout="centered")
    st.title("🛰️ Система моніторингу геопозицій")

    # Створення інтерфейсу управління в бічній панелі
    with st.sidebar:
        st.subheader("Географічні параметри")
        target_lat = st.number_input("Широта об'єкта:", value=48.9226, format="%.4f")
        target_lon = st.number_input("Довгота об'єкта:", value=24.7111, format="%.4f")
        map_zoom = st.slider("Рівень деталізації:", 5, 18, 13)
        
        st.divider()
        base_tiles = st.selectbox(
            "Тип підкладки:", 
            ["CartoDB positron", "OpenStreetMap", "CartoDB dark_matter"]
        )
        
        info_label = st.text_input("Опис точки:", "Центр міста")

    # Побудова картографічного об'єкта
    map_engine = folium.Map(
        location=[target_lat, target_lon], 
        zoom_start=map_zoom, 
        tiles=base_tiles
    )

    # Встановлення кастомного маркера
    folium.Marker(
        location=[target_lat, target_lon],
        popup=f"Координати: {target_lat}, {target_lon}",
        tooltip=info_label,
        icon=folium.Icon(color="darkblue", icon="cloud", prefix="fa")
    ).add_to(map_engine)

    # Додавання геометричного шару (Зона охоплення)
    folium.Circle(
        location=[target_lat, target_lon],
        radius=800,
        color="#2E86C1",
        fill=True,
        fill_opacity=0.2,
        weight=2
    ).add_to(map_engine)

    # Рендеринг карти
    map_output = st_folium(map_engine, width=700, height=450)

    # Обробка зворотного зв'язку від карти
    if map_output.get("last_object_clicked"):
        st.success(f"Ви обрали об'єкт на карті.")
    
    st.info("Лабораторна робота №22: Інтеграція Streamlit та Folium.")

if __name__ == "__main__":
    initialize_geo_app()
