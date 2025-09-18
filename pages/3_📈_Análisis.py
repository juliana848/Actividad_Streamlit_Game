import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Configuración de la página
st.set_page_config(
    page_title="🎮 Dashboard de Videojuegos", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo CSS personalizado
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #667eea;
    }
    .stSelectbox > div > div {
        background-color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# Título principal
st.markdown('<h1 class="main-header">🎮 Dashboard Avanzado de Videojuegos</h1>', unsafe_allow_html=True)

# Datos expandidos con más información
@st.cache_data
def load_data():
    data = {
        'Rank': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
        'Name': ['Wii Sports', 'Super Mario Bros.', 'Mario Kart Wii', 'Wii Play', 'Pokemon Red/Pokemon Blue',
                 'New Super Mario Bros.', 'Wii Fit', 'New Super Mario Bros. Wii', 'Tetris', 'Wii Sports Resort',
                 'Grand Theft Auto: San Andreas', 'Call of Duty: Modern Warfare 3', 'Call of Duty: Black Ops',
                 'Wii Fit Plus', 'Call of Duty: Black Ops II'],
        'Platform': ['Wii', 'NES', 'Wii', 'Wii', 'GB', 'DS', 'Wii', 'Wii', 'GB', 'Wii', 
                     'PS2', 'X360', 'Wii', 'Wii', 'PS3'],
        'Year': [2006, 1985, 2008, 2007, 1996, 2006, 2007, 2009, 1989, 2009, 
                 2004, 2011, 2010, 2009, 2012],
        'Genre': ['Sports', 'Platform', 'Racing', 'Misc', 'Role-Playing', 'Platform', 'Sports',
                  'Platform', 'Puzzle', 'Sports', 'Action', 'Shooter', 'Shooter', 'Sports', 'Shooter'],
        'Publisher': ['Nintendo', 'Nintendo', 'Nintendo', 'Nintendo', 'Nintendo', 'Nintendo', 'Nintendo',
                      'Nintendo', 'Nintendo', 'Nintendo', 'Rockstar Games', 'Activision', 'Activision',
                      'Nintendo', 'Activision'],
        'NA_Sales': [41.49, 29.08, 15.85, 14.03, 11.27, 11.37, 10.96, 14.59, 26.96, 15.75,
                     9.43, 9.03, 9.03, 9.09, 4.99],
        'EU_Sales': [29.02, 3.58, 12.88, 13.12, 8.8, 9.23, 7.97, 7.06, 2.9, 11.01,
                     0.4, 4.28, 4.28, 8.59, 4.83],
        'JP_Sales': [3.77, 6.81, 3.79, 1.35, 10.22, 6.5, 3.73, 4.7, 3.38, 3.28,
                     0.41, 0.13, 0.13, 2.53, 0.65],
        'Other_Sales': [8.46, 0.77, 3.31, 3.3, 1.0, 2.85, 2.9, 2.26, 0.53, 2.1,
                        0.85, 1.32, 1.32, 2.03, 1.29],
        'Global_Sales': [82.74, 40.24, 35.82, 33.0, 31.37, 29.89, 28.92, 29.02, 30.26, 30.88,
                         17.33, 14.76, 14.76, 22.24, 11.76],
        'Rating': ['E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'M', 'M', 'M', 'E', 'M']
    }
    return pd.DataFrame(data)

df = load_data()

# ================================
# SIDEBAR FILTROS MEJORADOS
# ================================
st.sidebar.markdown("## 🎯 Filtros Avanzados")

# Filtros más intuitivos
col1, col2 = st.sidebar.columns(2)

with col1:
    min_year = int(df['Year'].min())
    max_year = int(df['Year'].max())
    year_range = st.slider(
        "📅 Período", 
        min_year, max_year, 
        (min_year, max_year),
        help="Selecciona el rango de años"
    )

with col2:
    min_sales = float(df['Global_Sales'].min())
    max_sales = float(df['Global_Sales'].max())
    sales_range = st.slider(
        "💰 Ventas (M)", 
        min_sales, max_sales, 
        (min_sales, max_sales),
        help="Filtrar por ventas globales"
    )

# Filtros categóricos
genre_options = ["Todos"] + sorted(df["Genre"].unique().tolist())
genre_selection = st.sidebar.multiselect(
    "🎨 Géneros", 
    options=df["Genre"].unique(),
    default=df["Genre"].unique(),
    help="Selecciona uno o más géneros"
)

platform_options = ["Todas"] + sorted(df["Platform"].unique().tolist())
platform_selection = st.sidebar.multiselect(
    "🕹️ Plataformas",
    options=df["Platform"].unique(),
    default=df["Platform"].unique(),
    help="Selecciona una o más plataformas"
)

publisher_options = df["Publisher"].unique()
publisher_selection = st.sidebar.multiselect(
    "🏢 Publishers",
    options=publisher_options,
    default=publisher_options,
    help="Selecciona publishers"
)

# Aplicar filtros
df_filtered = df[
    (df["Year"] >= year_range[0]) & 
    (df["Year"] <= year_range[1]) &
    (df["Global_Sales"] >= sales_range[0]) & 
    (df["Global_Sales"] <= sales_range[1]) &
    (df["Genre"].isin(genre_selection if genre_selection else df["Genre"].unique())) &
    (df["Platform"].isin(platform_selection if platform_selection else df["Platform"].unique())) &
    (df["Publisher"].isin(publisher_selection if publisher_selection else df["Publisher"].unique()))
]

# ================================
# MÉTRICAS PRINCIPALES
# ================================
if not df_filtered.empty:
    st.markdown("## 📊 Métricas Principales")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_games = len(df_filtered)
        st.metric("🎮 Total Juegos", total_games)
    
    with col2:
        total_sales = df_filtered['Global_Sales'].sum()
        st.metric("💰 Ventas Totales", f"{total_sales:.1f}M")
    
    with col3:
        avg_sales = df_filtered['Global_Sales'].mean()
        st.metric("📈 Promedio Ventas", f"{avg_sales:.1f}M")
    
    with col4:
        top_game = df_filtered.loc[df_filtered['Global_Sales'].idxmax(), 'Name']
        st.metric("🏆 Juego Top", top_game.split()[0])

# ================================
# VISUALIZACIONES MEJORADAS
# ================================
if df_filtered.empty:
    st.error("❌ No hay datos que coincidan con los filtros seleccionados.")
else:
    # Layout en tabs para mejor organización
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Tendencias", "🏆 Rankings", "🌍 Regiones", "📊 Comparativas"])
    
    with tab1:
        st.markdown("### 📈 Análisis de Tendencias Temporales")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Ventas por año mejorado
            ventas_por_año = df_filtered.groupby("Year")["Global_Sales"].sum().reset_index()
            fig = px.line(
                ventas_por_año, 
                x="Year", 
                y="Global_Sales",
                title="Evolución de Ventas Globales",
                markers=True
            )
            fig.update_layout(
                xaxis_title="Año",
                yaxis_title="Ventas (Millones)",
                hovermode='x unified'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Lanzamientos por año
            juegos_por_año = df_filtered.groupby("Year").size().reset_index(name='Cantidad')
            fig = px.bar(
                juegos_por_año,
                x="Year",
                y="Cantidad",
                title="Lanzamientos por Año",
                color="Cantidad",
                color_continuous_scale="viridis"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.markdown("### 🏆 Rankings y Top Performers")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Top juegos con mejor diseño
            st.markdown("#### 🎮 Top 10 Juegos")
            top_games = df_filtered.nlargest(10, 'Global_Sales')
            fig = px.bar(
                top_games,
                y="Name",
                x="Global_Sales",
                color="Platform",
                orientation='h',
                title="Juegos Más Vendidos"
            )
            fig.update_layout(height=500, yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Top plataformas
            st.markdown("#### 🕹️ Plataformas por Ventas")
            platform_sales = df_filtered.groupby("Platform")["Global_Sales"].sum().reset_index()
            platform_sales = platform_sales.sort_values("Global_Sales", ascending=True)
            
            fig = px.bar(
                platform_sales,
                y="Platform",
                x="Global_Sales",
                orientation='h',
                color="Global_Sales",
                color_continuous_scale="plasma",
                title="Ventas por Plataforma"
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.markdown("### 🌍 Análisis por Regiones")
        
        # Crear datos para el mapa de calor regional
        regional_data = df_filtered[['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']].sum()
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Gráfico de barras apiladas por región
            region_df = pd.DataFrame({
                'Juego': df_filtered['Name'][:10],
                'Norteamérica': df_filtered['NA_Sales'][:10],
                'Europa': df_filtered['EU_Sales'][:10],
                'Japón': df_filtered['JP_Sales'][:10],
                'Otros': df_filtered['Other_Sales'][:10]
            })
            
            fig = px.bar(
                region_df,
                x='Juego',
                y=['Norteamérica', 'Europa', 'Japón', 'Otros'],
                title="Ventas por Región - Top 10 Juegos"
            )
            fig.update_layout(xaxis_tickangle=-45, height=500)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Pie chart de distribución regional
            fig = px.pie(
                values=regional_data.values,
                names=['Norteamérica', 'Europa', 'Japón', 'Otros'],
                title="Distribución Global de Ventas",
                hole=0.4
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.markdown("### 📊 Análisis Comparativo")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Scatter plot ventas vs año
            fig = px.scatter(
                df_filtered,
                x="Year",
                y="Global_Sales",
                size="Global_Sales",
                color="Genre",
                hover_name="Name",
                title="Relación Año vs Ventas",
                size_max=30
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Box plot por género
            fig = px.box(
                df_filtered,
                x="Genre",
                y="Global_Sales",
                title="Distribución de Ventas por Género"
            )
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
    
    # ================================
    # TABLA DE DATOS INTERACTIVA
    # ================================
    st.markdown("### 📋 Datos Detallados")
    
    # Configuración de columnas para mostrar
    columns_to_show = st.multiselect(
        "Selecciona columnas a mostrar:",
        options=df_filtered.columns.tolist(),
        default=['Name', 'Platform', 'Year', 'Genre', 'Global_Sales']
    )
    
    if columns_to_show:
        # Tabla filtrable y ordenable
        st.dataframe(
            df_filtered[columns_to_show].style.highlight_max(axis=0, subset=['Global_Sales'] if 'Global_Sales' in columns_to_show else []),
            use_container_width=True,
            height=400
        )
        
        # Opción de descarga
        csv = df_filtered.to_csv(index=False)
        st.download_button(
            label="📥 Descargar datos como CSV",
            data=csv,
            file_name="videojuegos_filtrados.csv",
            mime="text/csv"
        )

# ================================
# FOOTER
# ================================
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "🎮 Dashboard de Videojuegos | Datos de los juegos más vendidos de la historia"
    "</div>", 
    unsafe_allow_html=True
)