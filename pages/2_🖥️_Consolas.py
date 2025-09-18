import streamlit as st

st.set_page_config(
    page_title="🖥️ Consolas", 
    page_icon="🖥️",
    layout="wide"
)

# CSS limpio y moderno
st.markdown("""
<style>
    .retro-title {
        font-size: 3.5rem;
        font-weight: bold;
        text-align: center;
        color: #FF6B6B;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .era-card {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        border-radius: 20px;
        padding: 2.5rem;
        margin: 2rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .console-image {
        border-radius: 15px;
        box-shadow: 0 0 25px rgba(255, 107, 107, 0.4);
        transition: transform 0.3s ease;
        max-width: 100%;
        height: auto;
    }

    .console-image:hover {
        transform: scale(1.03);
    }
    
    .specs-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    
    .spec-card {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid rgba(255, 107, 107, 0.3);
        transition: all 0.3s ease;
    }
    
    .spec-card:hover {
        background: rgba(255, 107, 107, 0.1);
        border-color: rgba(255, 107, 107, 0.6);
        transform: translateY(-3px);
    }
    
    .generation-badge {
        display: inline-block;
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 25px;
        font-weight: bold;
        margin-bottom: 1rem;
        font-size: 0.9rem;
    }
    
    .timeline-item {
        background: #f8f9fa;
        border-left: 4px solid #FF6B6B;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
        border-radius: 0 10px 10px 0;
    }
    
    .consoles-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1rem;
        margin: 1.5rem 0;
    }
    
    .console-item {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #4ECDC4;
    }
    
    .games-section {
        background: linear-gradient(45deg, #FF9A9E, #FECFEF);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        color: #333;
    }
    
    .comparison-table {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="retro-title">🕹️ Evolución de las Consolas</h1>', unsafe_allow_html=True)

# Datos de consolas simplificados pero completos
eras_data = {
    "🎯 Los Orígenes (1972-1982)": {
        "descripcion": "Las primeras consolas trajeron los videojuegos a los hogares. Con gráficos simples pero jugabilidad revolucionaria, establecieron las bases de toda una industria.",
        "consolas_destacadas": [
            "Magnavox Odyssey (1972)",
            "Atari 2600 (1977)",
            "Intellivision (1979)",
            "ColecoVision (1982)"
        ],
        "caracteristicas": [
            "🎮 Controles simples con joystick",
            "📺 Conexión directa a televisores",
            "🎵 Sonidos básicos tipo beep",
            "🏠 Primeros juegos caseros",
            "🔲 Gráficos ultra simples"
        ],
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSN9NCdU2v21ZJUcFJyBhox-fXoiP5sNWF0yA&s",
        "ventas": "30 millones",
        "juegos_emblematicos": ["Pong", "Space Invaders", "Pac-Man", "Asteroids"],
        "generacion": "1ra - 2da Generación",
        "procesador": "1-2 MHz",
        "ram": "128 bytes - 1KB",
        "precio_epoca": "$100 - $300"
    },
    "🚀 Era 8 y 16 bits (1983-1995)": {
        "descripcion": "Nintendo y Sega dominaron con la NES y Genesis. Esta era definió los géneros clásicos y creó las franquicias más icónicas de la historia del gaming.",
        "consolas_destacadas": [
            "Nintendo Famicom/NES (1983)",
            "Sega Master System (1985)",
            "Super Nintendo (1990)",
            "Sega Genesis/Mega Drive (1988)"
        ],
        "caracteristicas": [
            "🎨 Sprites coloridos y detallados",
            "🎵 Bandas sonoras memorables",
            "🎮 Controles más precisos",
            "💾 Cartuchos de mayor capacidad",
            "👾 Nacimiento de Mario y Sonic"
        ],
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSX6ZKGbVpTEaDqLd_iN_wK7G7nl9zOODcJEA&s",
        "ventas": "150 millones",
        "juegos_emblematicos": ["Super Mario Bros.", "The Legend of Zelda", "Sonic the Hedgehog", "Metroid"],
        "generacion": "3ra - 4ta Generación",
        "procesador": "1.8 - 7.6 MHz",
        "ram": "2KB - 8KB",
        "precio_epoca": "$200 - $400"
    },
    "🌟 Revolución 3D (1995-2005)": {
        "descripcion": "Sony PlayStation y Nintendo 64 llevaron los juegos a la tercera dimensión. Los CD-ROM permitieron juegos más grandes y complejos que cambiaron todo.",
        "consolas_destacadas": [
            "Sony PlayStation (1994)",
            "Nintendo 64 (1996)",
            "Sega Saturn (1994)",
            "Sega Dreamcast (1998)"
        ],
        "caracteristicas": [
            "🎯 Primeros gráficos 3D reales",
            "💿 CD-ROM con más espacio",
            "🎮 Controles con stick analógico",
            "🔊 Audio de alta calidad",
            "📖 Historias cinematográficas"
        ],
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcShAIgVnerGvHi_AoXioA3YLlWv6Z3b-sALhA&s",
        "ventas": "220 millones",
        "juegos_emblematicos": ["Final Fantasy VII", "Super Mario 64", "Gran Turismo", "Metal Gear Solid"],
        "generacion": "5ta Generación",
        "procesador": "33 - 93 MHz",
        "ram": "2MB - 8MB",
        "precio_epoca": "$300 - $500"
    },
    "💎 Era Moderna (2005-presente)": {
        "descripcion": "Xbox 360, PS3 y Nintendo Wii iniciaron la era HD. Internet, motion controls y gráficos fotorrealistas redefinieron completamente el gaming.",
        "consolas_destacadas": [
            "Nintendo Wii (2006)",
            "Xbox 360 (2005)",
            "PlayStation 3 (2006)",
            "PlayStation 5 (2020)",
            "Xbox Series X (2020)",
            "Nintendo Switch (2017)"
        ],
        "caracteristicas": [
            "🖼️ Resolución HD, 4K y HDR",
            "🌐 Internet integrado",
            "🎮 Controles por movimiento",
            "📱 Conectividad móvil",
            "☁️ Gaming en la nube"
        ],
        "imagen": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRxY8oQKQbZ1pKOgOa5yzVdONQ8hVd1G2g5pA&s",
        "ventas": "500 millones+",
        "juegos_emblematicos": ["Wii Sports", "The Last of Us", "Halo 3", "God of War"],
        "generacion": "7ma - 9na Generación",
        "procesador": "3.2 - 3.8 GHz",
        "ram": "512MB - 16GB",
        "precio_epoca": "$300 - $700"
    }
}

# Sidebar simple
st.sidebar.markdown("## 🕰️ Máquina del Tiempo")
st.sidebar.markdown("---")

era_seleccionada = st.sidebar.selectbox(
    "**Selecciona una Era:**",
    list(eras_data.keys())
)

# Contenido principal
if era_seleccionada:
    data = eras_data[era_seleccionada]
    
    # Header de la era
    st.markdown(f"""
    <div class="era-card">
        <div class="generation-badge">{data['generacion']}</div>
        <h2 style="margin-bottom: 1rem; font-size: 2.5rem;">
            {era_seleccionada}
        </h2>
        <p style="font-size: 1.3rem; line-height: 1.8;">
            {data['descripcion']}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Layout principal
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Imagen principal
        st.markdown(f"""
        <div style="text-align: center; margin: 2rem 0;">
            <img src="{data['imagen']}" class="console-image" width="80%" alt="Consola de la era">
        </div>
        """, unsafe_allow_html=True)
        
        # Innovaciones
        st.markdown("### ⚡ Innovaciones Principales")
        st.markdown(f"""
        <div class="specs-grid">
            {"".join([f'<div class="spec-card"><h4 style="margin: 0; color: #4ECDC4;">{carac}</h4></div>' for carac in data['caracteristicas']])}
        </div>
        """, unsafe_allow_html=True)
        
        # Consolas destacadas
        st.markdown("### 🏆 Consolas Emblemáticas")
        st.markdown(f"""
        <div class="consoles-grid">
            {"".join([f'<div class="console-item"><strong>{consola}</strong></div>' for consola in data['consolas_destacadas']])}
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Especificaciones técnicas
        st.markdown("### 🔧 Especificaciones")
        
        specs = [
            ("💰 Ventas Totales", data['ventas']),
            ("⚡ Procesador", data['procesador']),
            ("🧠 Memoria RAM", data['ram']),
            ("💵 Precio Época", data['precio_epoca'])
        ]
        
        for spec_name, spec_value in specs:
            st.markdown(f"""
            <div style="background: rgba(76, 175, 80, 0.1); padding: 1rem; margin: 0.5rem 0; 
                       border-radius: 8px; border-left: 4px solid #4CAF50;">
                <strong>{spec_name}</strong><br>
                <span style="font-size: 1.1rem;">{spec_value}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Juegos emblemáticos
        st.markdown("### 🎯 Juegos Legendarios")
        st.markdown(f"""
        <div class="games-section">
            {"".join([f'<p style="margin: 0.5rem 0;"><strong>{i+1}.</strong> {juego}</p>' for i, juego in enumerate(data['juegos_emblematicos'])])}
        </div>
        """, unsafe_allow_html=True)

# Comparación simple entre eras
st.markdown("---")
st.markdown("### 📊 Comparación de Eras")

st.markdown("""
<div class="comparison-table">
    <table style="width: 100%; border-collapse: collapse;">
        <thead>
            <tr style="background: #343a40; color: white;">
                <th style="padding: 1rem; text-align: left;">Era</th>
                <th style="padding: 1rem; text-align: center;">Ventas</th>
                <th style="padding: 1rem; text-align: center;">Procesador</th>
                <th style="padding: 1rem; text-align: center;">Generación</th>
            </tr>
        </thead>
        <tbody>
""", unsafe_allow_html=True)

for era_name, era_info in eras_data.items():
    era_short = era_name.split('(')[0].strip()
    st.markdown(f"""
            <tr style="border-bottom: 1px solid #dee2e6;">
                <td style="padding: 1rem; font-weight: bold;">{era_short}</td>
                <td style="padding: 1rem; text-align: center;">{era_info['ventas']}</td>
                <td style="padding: 1rem; text-align: center;">{era_info['procesador']}</td>
                <td style="padding: 1rem; text-align: center;">{era_info['generacion']}</td>
            </tr>
    """, unsafe_allow_html=True)

st.markdown("""
        </tbody>
    </table>
</div>
""", unsafe_allow_html=True)

# Datos curiosos
st.markdown("### 🔍 Datos Curiosos")

curiosidades = [
    "🎮 El Atari 2600 se mantuvo 14 años en el mercado",
    "🕹️ Nintendo rescató la industria tras la crisis de 1983",
    "💿 PlayStation nació de una colaboración fallida con Nintendo",
    "🎯 Nintendo Wii superó en ventas a PS3 y Xbox 360 juntas",
    "🚀 PlayStation 2 es la consola más vendida de la historia",
    "🌟 Nintendo Switch revolucionó la portabilidad gaming"
]

st.markdown(f"""
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; margin: 2rem 0;">
    {"".join([f'<div style="background: linear-gradient(45deg, #667eea, #764ba2); color: white; padding: 1.5rem; border-radius: 10px; text-align: center;"><p style="margin: 0;">{curiosidad}</p></div>' for curiosidad in curiosidades])}
</div>
""", unsafe_allow_html=True)

# Estadísticas finales
st.markdown("---")
st.markdown("### 🏆 Récords de la Industria")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="background: #FF6B6B; color: white; padding: 2rem; border-radius: 15px; text-align: center;">
        <h2 style="margin: 0; font-size: 2.5rem;">100+</h2>
        <p style="margin: 0.5rem 0;">Consolas Creadas</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background: #4ECDC4; color: white; padding: 2rem; border-radius: 15px; text-align: center;">
        <h2 style="margin: 0; font-size: 2.5rem;">900M+</h2>
        <p style="margin: 0.5rem 0;">Ventas Totales</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background: #45B7D1; color: white; padding: 2rem; border-radius: 15px; text-align: center;">
        <h2 style="margin: 0; font-size: 2.5rem;">51</h2>
        <p style="margin: 0.5rem 0;">Años de Historia</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="background: #96CEB4; color: white; padding: 2rem; border-radius: 15px; text-align: center;">
        <h2 style="margin: 0; font-size: 2.5rem;">9</h2>
        <p style="margin: 0.5rem 0;">Generaciones</p>
    </div>
    """, unsafe_allow_html=True)

# Footer inspirador
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 3rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border-radius: 20px; margin-top: 3rem; color: white;'>
    <h2 style="margin-bottom: 1rem;">🎮 El Futuro del Gaming</h2>
    <p style='font-size: 1.2rem; line-height: 1.6; max-width: 800px; margin: 0 auto;'>
        Desde los simples bleeps del Pong hasta los mundos fotorrealistas de hoy, 
        las consolas han sido el corazón de una revolución cultural que conecta a 
        millones de personas alrededor del mundo. ¿Qué nos deparará la próxima generación?
    </p>
</div>
""", unsafe_allow_html=True)