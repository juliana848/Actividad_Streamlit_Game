import streamlit as st
import time

# Configuración de la página
st.set_page_config(
    page_title="El Mundo de los Videojuegos",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <div style="text-align: center;">
        <img src="https://media.istockphoto.com/id/1353479729/es/vector/juego-inal%C3%A1mbrico-joystick-controlador-gamepad-gamepad-inal%C3%A1mbrico-abstracto-dibujo-colorido.jpg?s=612x612&w=0&k=20&c=mp1eadgrTe4Jk9IYvYp28ZQykDB6xi9yHYe9ktunnuk=" 
             alt="La magia de los videojuegos 🎮" width="400">
    </div>
    """, 
    unsafe_allow_html=True
)

# CSS personalizado mejorado
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    /* Variables CSS para consistencia */
    :root {
        --primary-color: #00ffff;
        --bg-dark: #0c0c0c;
        --text-light: #f0f0f0;
        --accent-color: #1a1a1a;
    }

    /* Fondo principal */
    .main {
        background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 100%);
        min-height: 100vh;
    }
    
    /* Sidebar personalizado */
    .css-1d391kg {
        background: linear-gradient(180deg, #16213e 0%, #0f3460 100%);
    }

    /* Títulos con efecto neón mejorado */
    .neon-title {
        font-family: 'Orbitron', monospace;
        color: var(--text-light);
        text-shadow: 
            0 0 5px var(--primary-color),
            0 0 10px var(--primary-color),
            0 0 20px var(--primary-color),
            0 0 40px var(--primary-color);
        animation: neonPulse 2s ease-in-out infinite alternate;
        text-align: center;
        font-weight: 900;
        font-size: 3rem;
        margin: 2rem 0;
    }
            
    
    @keyframes neonPulse {
        from {
            text-shadow: 
                0 0 5px var(--primary-color),
                0 0 10px var(--primary-color),
                0 0 20px var(--primary-color),
                0 0 40px var(--primary-color);
        }
        to {
            text-shadow: 
                0 0 2px var(--primary-color),
                0 0 5px var(--primary-color),
                0 0 10px var(--primary-color),
                0 0 20px var(--primary-color);
        }
    }
    
    /* Tarjetas de información */
    .info-card {
        background: linear-gradient(145deg, #1e1e1e, #2d2d2d);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid var(--primary-color);
        box-shadow: 0 4px 15px rgba(0, 255, 255, 0.2);
        transition: all 0.3s ease;
    }
    
    .info-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0, 255, 255, 0.3);
    }
    
    /* Botones mejorados */
    .stButton > button {
        background: linear-gradient(45deg, var(--primary-color), #0066cc);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 1.5rem;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 255, 255, 0.4);
    }
    
    /* Contenedores de imágenes con hover */
    .image-gallery {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 2rem;
        margin: 2rem 0;
    }
    
    .image-item {
        position: relative;
        overflow: hidden;
        border-radius: 15px;
        transition: all 0.3s ease;
    }
    
    .image-item:hover {
        transform: scale(1.03);
    }
    
    .image-item img {
        width: 100%;
        height: 200px;
        object-fit: cover;
        border-radius: 15px;
        filter: brightness(0.8);
        transition: all 0.3s ease;
    }
    
    .image-item:hover img {
        filter: brightness(1.1);
        box-shadow: 0 0 20px var(--primary-color);
    }
    
    /* Texto descriptivo mejorado */
    .description-text {
        font-size: 1.1rem;
        line-height: 1.8;
        color: var(--text-light);
        text-align: justify;
        margin: 1.5rem 0;
        padding: 1rem;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        border-left: 4px solid var(--primary-color);
    }
    
    /* Métricas personalizadas */
    .custom-metric {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        border: 1px solid var(--primary-color);
        margin: 0.5rem;
    }
    
    /* Tabs mejorados */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        justify-content: center;
        background: rgba(0, 0, 0, 0.3);
        padding: 1rem;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(45deg, #1a1a1a, #2d2d2d);
        border: 2px solid transparent;
        border-radius: 25px;
        padding: 0.75rem 1.5rem;
        color: var(--text-light);
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        border-color: var(--primary-color);
        background: linear-gradient(45deg, #2d2d2d, #3d3d3d);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(45deg, var(--primary-color), #0066cc) !important;
        color: white !important;
        border-color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# Función para mostrar métricas
def show_metrics():
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="custom-metric">
            <h3>50+</h3>
            <p>Años de Historia</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="custom-metric">
            <h3>3.2B</h3>
            <p>Jugadores Mundiales</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="custom-metric">
            <h3>$347B</h3>
            <p>Valor de la Industria</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="custom-metric">
            <h3>8</h3>
            <p>Generaciones de Consolas</p>
        </div>
        """, unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="neon-title">🕹️ El Mundo de los Videojuegos</h1>', unsafe_allow_html=True)

# Descripción principal
st.markdown("""
<div class="description-text">
Sumérgete en un viaje épico por la evolución de la industria de los videojuegos. 
Desde los primeros experimentos en laboratorios universitarios hasta los mundos virtuales 
fotorrealistas de hoy, descubre cómo esta forma de arte interactivo ha revolucionado 
el entretenimiento mundial y se ha convertido en la industria cultural más lucrativa del planeta.
</div>
""", unsafe_allow_html=True)

# Mostrar métricas
show_metrics()

st.markdown("---")

# Tabs principales
tab1, tab2, tab3 = st.tabs(["🎮 Historia y Evolución", "🎨 Revolución Gráfica", "🌟 Futuro Gaming"])

with tab1:
    st.markdown("## 🎮 Historia y Evolución")
    
    # Timeline interactivo
    st.markdown("### 📅 Línea de Tiempo Interactive")
    
    timeline_data = {
        "1958": "Tennis for Two - El primer videojuego",
        "1972": "Pong - El primer videojuego comercial",
        "1977": "Atari 2600 - Gaming en casa",
        "1985": "NES - Renacimiento de la industria",
        "1995": "PlayStation - Era de los 32 bits",
        "2006": "Wii - Gaming casual masivo",
        "2020": "PS5/Xbox Series X - Nueva generación"
    }
    
    selected_year = st.select_slider(
        "Selecciona un año en la historia:",
        options=list(timeline_data.keys()),
        value="1985"
    )
    
    st.markdown(f"""
    <div class="info-card">
        <h3>{selected_year}</h3>
        <p>{timeline_data[selected_year]}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Contenido histórico expandido
    with st.expander("📖 Ver Historia Completa"):
        st.markdown("""
        **Los Pioneros (1950-1970s)**
        - Tennis for Two (1958): Creado por William Higinbotham en el Brookhaven National Laboratory
        - Spacewar! (1962): Desarrollado en el MIT, considerado el primer videojuego para computadora
        
        **La Era Arcade (1970s-1980s)**
        - Pong (1972): Atari revoluciona el entretenimiento casero
        - Space Invaders (1978): Establece el concepto de high score
        - Pac-Man (1980): Primer personaje icónico de los videojuegos
        
        **Revolución Casera (1980s-1990s)**
        - Crash de 1983: La industria americana colapsa temporalmente
        - NES (1985): Nintendo salva la industria con Super Mario Bros.
        - Era de 16-bits: Sega vs Nintendo, la primera gran guerra de consolas
        
        **Era Moderna (2000s-presente)**
        - PlayStation y la revolución 3D
        - Online gaming y los MMORPGs
        - Mobile gaming y la democratización
        - eSports: de pasatiempo a deporte profesional
        """)

with tab2:
    st.markdown("## 🎨 La Revolución Gráfica")
    
    # Selector de era gráfica
    era_grafica = st.radio(
        "Selecciona una era gráfica:",
        ["Píxeles (1970s-1980s)", "16-bit (1990s)", "3D Poligonal (1990s-2000s)", "HD (2000s-2010s)", "4K/VR (2010s-presente)"],
        horizontal=True
    )
    
    era_info = {
        "Píxeles (1970s-1980s)": {
            "descripcion": "La era dorada del pixel art. Cada sprite era una obra maestra de limitaciones técnicas.",
            "caracteristicas": ["8x8 píxeles para sprites", "Paletas de 4-16 colores", "60fps en pantallas CRT"],
            "ejemplos": "Pac-Man, Space Invaders, Donkey Kong"
        },
        "16-bit (1990s)": {
            "descripcion": "Explosión artística con más colores y detalles. Nacimiento de los grandes artistas pixel.",
            "caracteristicas": ["Sprites más grandes", "Paletas de 256 colores", "Efectos de scrolling paralelo"],
            "ejemplos": "Super Metroid, Street Fighter II, Chrono Trigger"
        },
        "3D Poligonal (1990s-2000s)": {
            "descripcion": "El salto dimensional. Mundos tridimensionales explorables por primera vez.",
            "caracteristicas": ["Renderizado en tiempo real", "Cámaras dinámicas", "Texturas mapeadas"],
            "ejemplos": "Super Mario 64, Final Fantasy VII, Quake"
        },
        "HD (2000s-2010s)": {
            "descripcion": "Búsqueda del fotorrealismo. Shaders avanzados y física realista.",
            "caracteristicas": ["Resoluciones 720p/1080p", "Iluminación dinámica", "Física avanzada"],
            "ejemplos": "Crysis, Uncharted, The Last of Us"
        },
        "4K/VR (2010s-presente)": {
            "descripcion": "La frontera actual: inmersión total y realismo indistinguible de la realidad.",
            "caracteristicas": ["Ray tracing en tiempo real", "4K/8K nativo", "Realidad virtual"],
            "ejemplos": "Cyberpunk 2077, Half-Life: Alyx, The Matrix Awakens"
        }
    }
    
    info = era_info[era_grafica]
    st.markdown(f"""
    <div class="info-card">
        <h3>{era_grafica}</h3>
        <p>{info['descripcion']}</p>
        <h4>Características técnicas:</h4>
        <ul>
    """, unsafe_allow_html=True)
    
    for caracteristica in info['caracteristicas']:
        st.markdown(f"<li>{caracteristica}</li>", unsafe_allow_html=True)
    
    st.markdown(f"""
        </ul>
        <p><strong>Ejemplos icónicos:</strong> {info['ejemplos']}</p>
    </div>
    """, unsafe_allow_html=True)

with tab3:
    st.markdown("## 🌟 El Futuro del Gaming")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🤖 Inteligencia Artificial")
        st.markdown("""
        <div class="info-card">
            <p><strong>NPCs Inteligentes:</strong> Personajes que aprenden y se adaptan al estilo de juego del jugador.</p>
            <p><strong>Generación Procedural:</strong> Mundos infinitos creados en tiempo real por IA.</p>
            <p><strong>Narrativas Dinámicas:</strong> Historias que cambian según las decisiones del jugador.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### ☁️ Cloud Gaming")
        st.markdown("""
        <div class="info-card">
            <p><strong>Streaming de Juegos:</strong> Jugar sin necesidad de hardware potente.</p>
            <p><strong>Acceso Universal:</strong> Cualquier dispositivo puede ejecutar juegos AAA.</p>
            <p><strong>Actualización Instantánea:</strong> Siempre la última versión disponible.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 🥽 Realidad Extendida (XR)")
        st.markdown("""
        <div class="info-card">
            <p><strong>VR Inalámbrico:</strong> Experiencias inmersivas sin cables.</p>
            <p><strong>AR Gaming:</strong> El mundo real como escenario de juego.</p>
            <p><strong>Haptic Feedback:</strong> Sensaciones táctiles ultra-realistas.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🌐 Metaverso Gaming")
        st.markdown("""
        <div class="info-card">
            <p><strong>Mundos Persistentes:</strong> Universos virtuales que nunca se apagan.</p>
            <p><strong>Economías Digitales:</strong> NFTs y criptomonedas nativas.</p>
            <p><strong>Socialización Total:</strong> Vivir, trabajar y jugar en mundos virtuales.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Predicciones futuristas
    st.markdown("### 🔮 Predicciones para 2030")
    
    predictions = st.multiselect(
        "¿Qué tecnologías crees que dominarán en 2030?",
        ["Interfaces cerebro-computadora", "Hologramas interactivos", "IA como Game Master", 
         "Mundos cuánticos", "Gaming en el espacio", "Realidad sintética total"],
        default=["IA como Game Master", "Realidad sintética total"]
    )
    
    if predictions:
        st.success(f"¡Interesante! Has seleccionado {len(predictions)} tecnologías futuristas.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888; padding: 2rem;'>
    <p>🎮 El Mundo de los Videojuegos - Una exploración interactiva</p>
</div>
""", unsafe_allow_html=True)