import streamlit as st

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="CinePrompt Builder IA", layout="wide", page_icon="🎬")

# --- BASE DE DATOS (PDF 1 & 2) ---

ESTILOS_ARTISTICOS = {
    "Estilo Documental y Realista": ["Candid Photography", "Street Photography", "Analogue Photography", "Lo-Fi Photography", "Archival Footage Still", "VHS Quality", "Super 8mm", "Found Footage", "Night Photography"],
    "Clásico e Histórico": ["Art Deco", "Art Nouveau", "Baroque", "Renaissance", "Tenebrism", "Vintage Poster Art"],
    "Digital y Moderno": ["Cyberpunk", "Vaporwave", "Pixel Art", "Glitch Art", "Anime", "Vector Art"],
    "Óptico y Fotográfico": ["Infrared Photography", "Double Exposure", "Tilt-Shift", "Fish-eye", "Macro Photography"]
}

MEDIOS_VISUALES = ["Cinematic Film Still", "Documentary Footage", "Analog Photography", "3D Render (Unreal Engine 5)", "Digital Painting", "Shot on 35mm", "Shot on 16mm"]
GENEROS = ["Documentary", "Sci-Fi", "Fantasy", "Horror", "Dystopian", "Cyberpunk", "Western", "Noir", "Historical", "Nature"]
PLANOS = ["Extreme Close-up", "Close-up", "Medium Shot", "Full Body Shot", "Wide Shot", "Extreme Wide Shot", "Aerial View", "Low Angle", "High Angle"]

# Pág 247 Toolkit: Motion Enhancement Keywords
MOVIMIENTOS_VIDEO = [
    "Static Camera (No movement)",
    "Slow Pan Right", "Slow Pan Left",
    "Slow Zoom In", "Fast Zoom Burst",
    "Tracking Shot", "Dolly Zoom (Vertigo Effect)",
    "Handheld Shaky Cam", "Drone Flyover",
    "Tilt Up", "Tilt Down",
    "Orbit / Arc Shot"
]

# Pág 264 Toolkit: Mood Modifiers
ATMOSFERAS = [
    "Cinematic & Moody", "Dreamy & Ethereal", "Gritty & Dark", 
    "Vibrant & Energetic", "Melancholic & Blue", "Hazy & Mysterious",
    "Golden Hour Warmth", "Cold & Sterile", "Noir Shadowy"
]

# --- INTERFAZ DE USUARIO ---

st.title("🎬 CinePrompt Builder: Imágenes y Video IA")
st.markdown("Herramienta avanzada basada en *The Visual Prompt Toolkit* para generar prompts de **Imágenes** y **Video (Keyframes)**.")

# SELECCIÓN GLOBAL DE ESTILO (Aplica a ambas pestañas)
with st.expander("🎨 Configuración Global de Estilo (Define el Look)", expanded=True):
    col_g1, col_g2, col_g3 = st.columns(3)
    with col_g1:
        genero = st.selectbox("Género", GENEROS)
    with col_g2:
        medio = st.selectbox("Medio Visual", MEDIOS_VISUALES)
    with col_g3:
        cat_estilo = st.selectbox("Categoría Estilo", list(ESTILOS_ARTISTICOS.keys()))
        estilo_esp = st.selectbox("Estilo Específico", ESTILOS_ARTISTICOS[cat_estilo])

# PESTAÑAS PRINCIPALES
tab_img, tab_vid = st.tabs(["📸 Generador de Imágenes", "🎥 Generador de Video (10s)"])

# --- PESTAÑA 1: IMÁGENES (Lógica Original Mejorada) ---
with tab_img:
    c1, c2 = st.columns([1, 1])
    with c1:
        st.subheader("Detalles de la Imagen")
        sujeto_img = st.text_input("Sujeto", placeholder="Ej: warrior woman in armor")
        accion_img = st.text_input("Acción", placeholder="Ej: swinging a sword")
        entorno_img = st.text_input("Entorno", placeholder="Ej: misty forest ruins")
        plano_img = st.selectbox("Plano", PLANOS, index=4)
        
        calidad_img = st.multiselect("Calidad/Lente", ["8k", "Masterpiece", "Film Grain", "Bokeh"], default=["8k", "Masterpiece"])

    # Construcción Prompt Imagen
    prompt_img_parts = [estilo_esp, f"{genero} genre", medio, plano_img]
    if sujeto_img: prompt_img_parts.append(f"of {sujeto_img}")
    if accion_img: prompt_img_parts.append(f", {accion_img}")
    if entorno_img: prompt_img_parts.append(f", set in {entorno_img}")
    prompt_img_parts.extend(calidad_img)
    final_prompt_img = ", ".join(prompt_img_parts)

    with c2:
        st.info("Copia este prompt para Midjourney o Stable Diffusion")
        st.code(final_prompt_img, language="text")

# --- PESTAÑA 2: VIDEO (NUEVA LÓGICA) ---
with tab_vid:
    st.markdown("### 🎞️ Flujo de Trabajo para Video (Runway Gen-3, Luma, Kling)")
    st.caption("Genera prompts para el Primer Frame (Inicio), Último Frame (Final) y la guía de Movimiento/Atmósfera.")

    col_v1, col_v2 = st.columns([1, 2])

    with col_v1:
        st.markdown("#### 1. Guión de la Escena")
        sujeto_vid = st.text_input("Sujeto Principal", placeholder="Ej: astronaut walking")
        entorno_vid = st.text_input("Escenario", placeholder="Ej: red mars surface")
        
        st.markdown("#### 2. Transformación (10 segs)")
        cambio_accion = st.text_input("¿Qué cambia al final? (Opcional)", placeholder="Ej: finds a shining artifact / looks at camera")
        
        st.markdown("#### 3. Técnica")
        movimiento_cam = st.selectbox("Movimiento de Cámara", MOVIMIENTOS_VIDEO)
        atmosfera = st.selectbox("Atmósfera / Iluminación", ATMOSFERAS)
        
        velocidad = st.slider("Intensidad de Movimiento", 1, 10, 5)

    # Lógica de Construcción de Prompts de Video
    base_style = f"{estilo_esp}, {genero} genre, {medio}"
    
    # Prompt Frame 1 (Inicio)
    p_frame1 = [base_style, "START FRAME", f"{sujeto_vid}", f"in {entorno_vid}", atmosfera, "sharp focus"]
    
    # Prompt Frame Last (Final) - Incorpora el cambio
    accion_final = cambio_accion if cambio_accion else "same pose"
    # Si hay zoom, el encuadre cambia teóricamente, pero lo dejamos a la IA
    p_frame_last = [base_style, "END FRAME", f"{sujeto_vid}", f"{accion_final}", f"in {entorno_vid}", atmosfera, "matching style"]

    # Prompt Atmósfera y Movimiento (Técnico)
    p_motion = [
        f"Cinematic motion: {movimiento_cam}",
        f"Atmosphere: {atmosfera}",
        f"Motion Speed: {velocidad}",
        "high consistency", "smooth transition", "no morphing"
    ]

    with col_v2:
        st.subheader("📋 Prompts Generados")
        
        st.markdown("**(A) Prompt Visual: Primer Frame (Inicio)**")
        st.code(", ".join(p_frame1), language="text")
        
        st.markdown("**(B) Prompt Visual: Último Frame (Final)**")
        st.caption("Úsalo en la sección 'End Frame' de tu herramienta de video para guiar la transformación.")
        st.code(", ".join(p_frame_last), language="text")
        
        st.markdown("**(C) Prompt de Movimiento y Atmósfera**")
        st.caption("Pega esto en la caja de texto principal para definir CÓMO se mueve la cámara y la luz.")
        st.code(", ".join(p_motion), language="text")

        st.info(f"💡 **Tip de Toolkit (Pág. 247):** Has seleccionado *'{movimiento_cam}'*. Para videos de 10 segundos, asegúrate de que el cambio entre el Frame Inicial y Final no sea demasiado drástico para evitar deformaciones (morphing).")