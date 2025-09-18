import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="🎮 Géneros", 
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado mejorado
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    .main-title {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientAnimation 3s ease infinite;
        margin-bottom: 2rem;
        text-shadow: 0 0 30px rgba(255, 255, 255, 0.3);
    }
    
    @keyframes gradientAnimation {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .genre-card {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .genre-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
    }
    
    .image-container {
        display: flex;
        justify-content: center;
        margin: 2rem 0;
        position: relative;
    }

    .game-image {
        border-radius: 15px;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
        transition: all 0.3s ease-in-out;
        border: 2px solid rgba(0, 255, 255, 0.3);
    }

    .game-image:hover {
        transform: scale(1.03) rotateY(5deg);
        box-shadow: 0 0 40px rgba(0, 255, 255, 0.8);
        border-color: rgba(0, 255, 255, 0.8);
    }
    
    .genre-stats {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 4px solid #00ffff;
    }
    
    .feature-list {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .stRadio > div {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 1rem;
    }
    
    .metric-container {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
        border-radius: 15px;
        color: #333;
        margin: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Título principal animado
st.markdown('<h1 class="main-title">🎮 Universo de Géneros Gaming</h1>', unsafe_allow_html=True)

# Datos de géneros expandidos
generos_data = {
    "🕹️ Acción-Aventura": {
        "descripcion": "Este género combina la exploración y la resolución de puzzles con combates intensos y una narrativa profunda. Los jugadores suelen embarcarse en una búsqueda épica que los lleva a través de vastos mundos.",
        "caracteristicas": [
            "🗺️ Exploración de mundos abiertos",
            "⚔️ Sistema de combate dinámico", 
            "🧩 Resolución de puzzles",
            "📖 Narrativa cinematográfica",
            "🎯 Misiones principales y secundarias"
        ],
        "ejemplos": ["The Legend of Zelda: Breath of the Wild", "God of War", "Uncharted 4", "Assassin's Creed", "Horizon Zero Dawn"],
        "imagen": "https://sm.ign.com/t/ign_es/screenshot/default/wallpapersden_rasy.1280.jpg",
        "popularidad": 85,
        "dificultad": "Media-Alta",
        "duracion": "20-100 horas"
    },
    "🧙‍♂️ Juegos de Rol (RPG)": {
        "descripcion": "Los RPG se centran en la progresión del personaje, la toma de decisiones y una rica narrativa. Los jugadores controlan a un protagonista que evoluciona a lo largo de la historia, mejorando sus habilidades y equipo.",
        "caracteristicas": [
            "📊 Sistema de niveles y estadísticas",
            "⚡ Habilidades y magias personalizables",
            "👥 Gestión de party/equipo",
            "🎭 Diálogos ramificados",
            "🎒 Inventario y crafting"
        ],
        "ejemplos": ["The Witcher 3", "Final Fantasy VII", "Elden Ring", "Persona 5", "Mass Effect"],
        "imagen": "https://media.vandal.net/i/1440x1080/8-2023/20238111540348_1.jpg",
        "popularidad": 90,
        "dificultad": "Media-Alta",
        "duracion": "40-200 horas"
    },
    "♟️ Estrategia": {
        "descripcion": "En los juegos de estrategia, el éxito depende de la planificación, la gestión de recursos y la toma de decisiones tácticas. Los jugadores deben construir ejércitos o civilizaciones para alcanzar sus objetivos.",
        "caracteristicas": [
            "🏗️ Construcción de bases/ciudades",
            "💰 Gestión de recursos",
            "⚔️ Tácticas militares",
            "🧠 Planificación a largo plazo",
            "🌍 Diplomacia y alianzas"
        ],
        "ejemplos": ["Age of Empires IV", "Civilization VI", "StarCraft II", "Total War: Warhammer", "XCOM 2"],
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTcomKDjKHDhH-uMMe57ktMViEwzfy5BdO3NA&s",
        "popularidad": 75,
        "dificultad": "Alta",
        "duracion": "15-300 horas"
    },
    "🏃‍♂️ Plataformas": {
        "descripcion": "Los juegos de plataformas se centran en saltar, correr y navegar por niveles llenos de obstáculos. Requieren precisión, timing perfecto y habilidad para superar desafíos cada vez más complejos.",
        "caracteristicas": [
            "🦘 Mecánicas de salto precisas",
            "🏃‍♂️ Movimiento fluido y ágil",
            "🎯 Colección de objetos/monedas",
            "🚧 Obstáculos y trampas",
            "⏱️ Desafíos de tiempo"
        ],
        "ejemplos": ["Super Mario Odyssey", "Celeste", "Hollow Knight", "Ori and the Blind Forest", "Crash Bandicoot"],
        "imagen": "https://alfabetajuega.com/hero/2021/04/celeste.jpg?width=768&aspect_ratio=16:9&format=nowebp",
        "popularidad": 80,
        "dificultad": "Media",
        "duracion": "8-30 horas"
    }
}

# Sidebar mejorado
st.sidebar.markdown("## 🎯 Explorador de Géneros")
st.sidebar.markdown("---")

genero_seleccionado = st.sidebar.radio(
    "**Selecciona un género para explorar:**",
    list(generos_data.keys()),
    help="Cada género tiene características únicas y ejemplos representativos"
)

# Métricas rápidas en sidebar
if genero_seleccionado:
    data = generos_data[genero_seleccionado]
    st.sidebar.markdown("### 📊 Datos Rápidos")
    st.sidebar.metric("Popularidad", f"{data['popularidad']}/100")
    st.sidebar.metric("Dificultad", data['dificultad'])
    st.sidebar.metric("Duración Típica", data['duracion'])

# Contenido principal
if genero_seleccionado:
    data = generos_data[genero_seleccionado]
    
    # Header del género
    st.markdown(f"""
    <div class="genre-card">
        <h2 style="color: #00ffff; font-family: 'Orbitron', monospace;">
            {genero_seleccionado}
        </h2>
        <p style="font-size: 1.2rem; line-height: 1.6;">
            {data['descripcion']}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Layout en columnas
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Imagen principal
        st.markdown(f"""
        <div class="image-container">
            <img src="{data['imagen']}" class="game-image" width="500" alt="Imagen representativa del género">
        </div>
        """, unsafe_allow_html=True)
        
        # Características del género
        st.markdown("### 🔥 Características Principales")
        caracteristicas_html = "<div class='feature-list'><ul>"
        for caracteristica in data['caracteristicas']:
            caracteristicas_html += f"<li style='margin: 0.5rem 0; font-size: 1.1rem;'>{caracteristica}</li>"
        caracteristicas_html += "</ul></div>"
        st.markdown(caracteristicas_html, unsafe_allow_html=True)
    
    with col2:
        # Estadísticas del género
        st.markdown("### 📈 Estadísticas")
        
        # Gráfico de radar para características
        categories = ['Popularidad', 'Accesibilidad', 'Profundidad', 'Rejugabilidad', 'Innovación']
        
        if genero_seleccionado == "🕹️ Acción-Aventura":
            values = [85, 70, 80, 75, 85]
        elif genero_seleccionado == "🧙‍♂️ Juegos de Rol (RPG)":
            values = [90, 60, 95, 90, 70]
        elif genero_seleccionado == "♟️ Estrategia":
            values = [75, 40, 90, 95, 80]
        else:  # Plataformas
            values = [80, 90, 60, 80, 75]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=genero_seleccionado,
            line_color='cyan'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=False,
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Top juegos del género
        st.markdown("### 🏆 Juegos Emblemáticos")
        for i, juego in enumerate(data['ejemplos'][:5], 1):
            st.markdown(f"**{i}.** {juego}")
    
    # Sección de comparación entre géneros
    st.markdown("---")
    st.markdown("### 📊 Comparación de Géneros")
    
    # Crear DataFrame para comparación
    comparison_data = []
    for genre, info in generos_data.items():
        comparison_data.append({
            'Género': genre,
            'Popularidad': info['popularidad'],
            'Ejemplos': len(info['ejemplos'])
        })
    
    df_comparison = pd.DataFrame(comparison_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de barras de popularidad
        fig_bar = px.bar(
            df_comparison, 
            x='Género', 
            y='Popularidad',
            color='Popularidad',
            color_continuous_scale='viridis',
            title="Popularidad por Género"
        )
        fig_bar.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    with col2:
        # Gráfico circular de distribución
        fig_pie = px.pie(
            df_comparison,
            values='Popularidad',
            names='Género',
            title="Distribución de Popularidad"
        )
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        st.plotly_chart(fig_pie, use_container_width=True)

# Footer informativo
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; margin-top: 2rem;'>
    <h3 style='color: white; margin-bottom: 1rem;'>🎮 ¿Sabías que?</h3>
    <p style='color: white; font-size: 1.1rem;'>
        Los géneros de videojuegos no son mutuamente excluyentes. Muchos juegos modernos combinan elementos 
        de múltiples géneros para crear experiencias únicas e innovadoras.
    </p>
</div>
""", unsafe_allow_html=True)