# config/game_data.py
"""
Datos centralizados para la aplicación de videojuegos
"""

# Datos históricos de consolas
CONSOLE_HISTORY = {
    "1977": {
        "name": "Atari 2600",
        "description": "La primera consola exitosa para el hogar",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/b/b9/Atari-2600-Wood-4Sw-Set.jpg",
        "significance": "Popularizó los cartuchos intercambiables"
    },
    "1985": {
        "name": "Nintendo NES",
        "description": "Salvó la industria después del crash de 1983",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/82/NES-Console-Set.jpg",
        "significance": "Estableció estándares de calidad y licencias"
    },
    "1989": {
        "name": "Game Boy",
        "description": "Revolucionó el gaming portátil",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/f/f4/Game-Boy-FL.jpg",
        "significance": "Primer éxito masivo en gaming portátil"
    },
    "1994": {
        "name": "Sony PlayStation",
        "description": "Trajo los gráficos 3D al mainstream",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/9/95/PSX-Console-wController.jpg",
        "significance": "Popularizó los CDs como medio de almacenamiento"
    },
    "2006": {
        "name": "Nintendo Wii",
        "description": "Introdujo el control por movimiento",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/1/14/Wii-console.jpg",
        "significance": "Atrajo a audiencias no tradicionales"
    }
}

# Géneros de videojuegos con información detallada
GAME_GENRES = {
    "Acción-Aventura": {
        "description": "Combina exploración, combate y resolución de puzzles",
        "characteristics": [
            "Mundos abiertos o semi-abiertos",
            "Progresión del personaje",
            "Narrativa cinematográfica",
            "Combate en tiempo real"
        ],
        "examples": ["The Legend of Zelda", "Grand Theft Auto", "Assassin's Creed", "Red Dead Redemption"],
        "icon": "🗡️"
    },
    "RPG": {
        "description": "Enfoque en desarrollo de personajes y narrativa profunda",
        "characteristics": [
            "Sistema de niveles y estadísticas",
            "Toma de decisiones morales",
            "Personalización profunda",
            "Múltiples finales"
        ],
        "examples": ["Final Fantasy", "The Elder Scrolls", "Witcher", "Persona"],
        "icon": "🧙‍♂️"
    },
    "Estrategia": {
        "description": "Requiere planificación táctica y gestión de recursos",
        "characteristics": [
            "Gestión de recursos",
            "Planificación a largo plazo",
            "Múltiples unidades controlables",
            "Vista aérea o isométrica"
        ],
        "examples": ["Age of Empires", "Civilization", "StarCraft", "XCOM"],
        "icon": "⚔️"
    },
    "FPS": {
        "description": "Combate en primera persona con armas",
        "characteristics": [
            "Perspectiva en primera persona",
            "Reflejos rápidos",
            "Multijugador competitivo",
            "Variedad de armas"
        ],
        "examples": ["Call of Duty", "Counter-Strike", "Doom", "Valorant"],
        "icon": "🎯"
    },
    "Plataformas": {
        "description": "Navegación precisa a través de niveles con obstáculos",
        "characteristics": [
            "Salto y movimiento precisos",
            "Niveles diseñados verticalmente",
            "Power-ups y coleccionables",
            "Progresión por mundos"
        ],
        "examples": ["Super Mario", "Sonic", "Crash Bandicoot", "Rayman"],
        "icon": "🏃‍♂️"
    },
    "Puzzle": {
        "description": "Desafía la lógica y resolución de problemas",
        "characteristics": [
            "Mecánicas simples, profundidad compleja",
            "Progresión gradual de dificultad",
            "Múltiples soluciones",
            "Satisfacción intelectual"
        ],
        "examples": ["Tetris", "Portal", "Monument Valley", "The Witness"],
        "icon": "🧩"
    }
}

# Evolución gráfica con detalles técnicos
GRAPHICS_EVOLUTION = {
    "8-bit (1970s-1980s)": {
        "resolution": "256x240",
        "colors": "56 colores disponibles, 25 simultáneos",
        "memory": "2KB RAM",
        "breakthrough": "Sprites y backgrounds separados",
        "iconic_games": ["Pac-Man", "Super Mario Bros.", "Mega Man"]
    },
    "16-bit (1990s)": {
        "resolution": "320x224 hasta 512x448",
        "colors": "32,768 colores, 256 simultáneos",
        "memory": "64KB-4MB",
        "breakthrough": "Mode 7 (rotación y escalado)",
        "iconic_games": ["Super Metroid", "Street Fighter II", "Chrono Trigger"]
    },
    "32-bit (1990s)": {
        "resolution": "320x240 hasta 640x480",
        "colors": "16.7 millones",
        "memory": "2MB-32MB",
        "breakthrough": "Gráficos 3D en tiempo real",
        "iconic_games": ["Final Fantasy VII", "Tekken 3", "Crash Bandicoot"]
    },
    "HD (2000s-2010s)": {
        "resolution": "1280x720 hasta 1920x1080",
        "colors": "Billions (32-bit color depth)",
        "memory": "512MB-8GB",
        "breakthrough": "Shaders programables, física realista",
        "iconic_games": ["Crysis", "The Last of Us", "Skyrim"]
    },
    "4K+ (2010s-presente)": {
        "resolution": "3840x2160 hasta 7680x4320",
        "colors": "HDR (High Dynamic Range)",
        "memory": "16GB-32GB",
        "breakthrough": "Ray tracing en tiempo real, VR",
        "iconic_games": ["Cyberpunk 2077", "Half-Life: Alyx", "The Matrix Awakens"]
    }
}

# Datos de ventas (expandidos)
BEST_SELLING_GAMES = [
    {"name": "Minecraft", "sales": 300, "year": 2011, "platform": "Multi", "genre": "Sandbox"},
    {"name": "Grand Theft Auto V", "sales": 190, "year": 2013, "platform": "Multi", "genre": "Acción-Aventura"},
    {"name": "Tetris (EA)", "sales": 100, "year": 2006, "platform": "Mobile", "genre": "Puzzle"},
    {"name": "Wii Sports", "sales": 82.9, "year": 2006, "platform": "Wii", "genre": "Sports"},
    {"name": "PlayerUnknown's Battlegrounds", "sales": 75, "year": 2017, "platform": "Multi", "genre": "Battle Royale"},
    {"name": "Super Mario Bros.", "sales": 40.2, "year": 1985, "platform": "NES", "genre": "Plataformas"},
    {"name": "Pokémon Red/Green/Blue", "sales": 31.4, "year": 1996, "platform": "Game Boy", "genre": "RPG"},
    {"name": "Mario Kart 8 + Deluxe", "sales": 63.9, "year": 2014, "platform": "Wii U/Switch", "genre": "Racing"},
    {"name": "Red Dead Redemption 2", "sales": 55, "year": 2018, "platform": "Multi", "genre": "Acción-Aventura"},
    {"name": "The Witcher 3", "sales": 50, "year": 2015, "platform": "Multi", "genre": "RPG"}
]

# Tendencias futuras
FUTURE_TRENDS = {
    "Cloud Gaming": {
        "description": "Juegos streaming sin necesidad de hardware potente",
        "impact": "Alto",
        "timeline": "2025-2030",
        "companies": ["Google Stadia", "Xbox Game Pass", "PlayStation Now", "GeForce Now"]
    },
    "Inteligencia Artificial": {
        "description": "NPCs inteligentes y generación procedural avanzada",
        "impact": "Muy Alto",
        "timeline": "2024-2028",
        "companies": ["OpenAI", "DeepMind", "NVIDIA", "Unity"]
    },
    "Realidad Virtual/Aumentada": {
        "description": "Inmersión total en mundos virtuales",
        "impact": "Alto",
        "timeline": "2025-2035",
        "companies": ["Meta", "Apple", "HTC", "Sony"]
    },
    "Blockchain Gaming": {
        "description": "Propiedad real de assets digitales",
        "impact": "Medio",
        "timeline": "2024-2030",
        "companies": ["Axie Infinity", "The Sandbox", "Decentraland"]
    }
}

# Configuración de colores para gráficos
CHART_COLORS = {
    "primary": "#00ffff",
    "secondary": "#ff6b6b",
    "accent": "#4ecdc4",
    "warning": "#ffe066",
    "success": "#51cf66",
    "gradient": ["#667eea", "#764ba2", "#f093fb", "#f5576c", "#4facfe", "#00f2fe"]
}