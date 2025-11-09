import streamlit as st
import random

# --- Configuración inicial ---
st.set_page_config(page_title="🎯 Adivina el Número", page_icon="🎮")

st.title("🎯 ¡Adivina el número!")
st.write("Pon a prueba tu suerte y tu intuición. Selecciona una dificultad y empieza a jugar.")

# --- Elegir dificultad ---
dificultad = st.selectbox(
    "🎚️ Elige una dificultad:",
    ("Fácil (1-50, 10 intentos)", "Medio (1-100, 7 intentos)", "Difícil (1-200, 5 intentos)")
)

# Configura los límites según la dificultad elegida
if dificultad.startswith("Fácil"):
    limite, intentos_max = 50, 10
elif dificultad.startswith("Medio"):
    limite, intentos_max = 100, 7
else:
    limite, intentos_max = 200, 5

# --- Inicializar el estado del juego ---
if "numero_secreto" not in st.session_state:
    st.session_state.numero_secreto = random.randint(1, limite)
    st.session_state.intentos = 0
    st.session_state.juego_terminado = False

# --- Mostrar el número ingresado ---
if not st.session_state.juego_terminado:
    intento = st.number_input(
        f"🔢 Ingresa un número entre 1 y {limite}:",
        min_value=1, max_value=limite, step=1
    )

    if st.button("🎯 Probar suerte"):
        st.session_state.intentos += 1

        if intento < st.session_state.numero_secreto:
            st.warning("📉 Demasiado bajo.")
        elif intento > st.session_state.numero_secreto:
            st.info("📈 Demasiado alto.")
        else:
            st.success(f"🎉 ¡Correcto! Adivinaste el número {st.session_state.numero_secreto} en {st.session_state.intentos} intentos.")
            st.session_state.juego_terminado = True

        intentos_restantes = intentos_max - st.session_state.intentos
        st.write(f"🧮 Intentos restantes: {intentos_restantes}")

        if st.session_state.intentos >= intentos_max and not st.session_state.juego_terminado:
            st.error(f"💀 Se acabaron tus intentos. El número era {st.session_state.numero_secreto}.")
            st.session_state.juego_terminado = True

else:
    st.subheader("¿Quieres jugar otra vez o cambiar la dificultad?")
    if st.button("🔁 Reiniciar juego"):
        # Limpia todos los valores guardados para comenzar de cero
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# --- Pie de página ---
st.markdown("---")
st.caption("🎮 Creado por Sebas & Kael - Versión Web con Streamlit")
