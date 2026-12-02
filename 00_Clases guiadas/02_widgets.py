import streamlit as st

st.title("🎛️ Laboratorio de Widgets Interactivos")
st.caption("Mueve cualquier control y observa cómo la página reacciona al instante.")

# --- 1. Entrada de texto y número ---
nombre = st.text_input("¿Cómo te llamas?", value="Data Scientist")
edad = st.number_input("¿Cuántos años tienes?", min_value=10, max_value=100, value=25, step=1)

# --- 2. Slider (el favorito para modelos de ML) ---
horas_estudio = st.slider(
    "¿Cuántas horas practicas Python a la semana?",
    min_value=1,
    max_value=40,
    value=10,
)

# --- 3. Desplegable (selectbox) y selección múltiple (multiselect) ---
rol = st.selectbox(
    "¿Qué rama de los datos te llama más la atención?",
    ["Machine Learning", "Análisis de Datos (EDA)", "Ingeniería de Datos", "IA Generativa"],
)

herramientas = st.multiselect(
    "¿Qué herramientas dominas ya?",
    ["Python", "Pandas", "SQL", "Scikit-Learn", "Plotly", "Streamlit", "uv"],
    default=["Python", "Pandas"],
)

# --- 4. Checkbox para mostrar/ocultar contenido ---
mostrar_resumen = st.checkbox("Mostrar mi tarjeta de perfil", value=True)

if mostrar_resumen:
    st.divider()
    st.subheader(f"🪪 Perfil de {nombre}")
    st.write(f"- **Edad:** {edad} años")
    st.write(f"- **Especialidad favorita:** {rol}")
    st.write(f"- **Práctica semanal:** {horas_estudio} horas ({horas_estudio * 4} h/mes)")
    st.write(f"- **Stack actual:** {', '.join(herramientas) if herramientas else 'Empezando hoy'}")

# --- 5. Botón + Memoria persistente con st.session_state ---
st.divider()
st.subheader("🧠 Mini-demo de st.session_state (Memoria entre clics)")

# Inicializamos el contador solo la primera vez que se abre la web
if "clics" not in st.session_state:
    st.session_state.clics = 0

if st.button("👏 ¡Celebrar mi progreso!", type="primary"):
    st.session_state.clics += 1
    st.toast(f"¡Llevas {st.session_state.clics} celebraciones!", icon="🎉")
    if st.session_state.clics == 1:
        st.balloons()

st.write(f"Contador guardado en `st.session_state`: **{st.session_state.clics}**")
