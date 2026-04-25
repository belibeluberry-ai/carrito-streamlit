import streamlit as st
import time

st.title("Simulación de Movimiento en Streamlit 🏎️")

pista = st.empty()

# 🎛️ Control de velocidad
velocidad = st.slider("Velocidad del coche 💨", 1, 100, 50)

# Convertimos la velocidad en tiempo de espera
delay = 0.2 - (velocidad / 500)  
# Más velocidad = menos delay

if st.button("¡Arrancar motores!"):
    for i in range(100, -1, -2):
        escena = f"""
        <div style="background-color:#87CEEB; padding:20px; border-radius:10px;">
            
            <!-- Nubes -->
            <div style="font-size:30px;">
                ☁️ ☁️ ☁️
            </div>

            <!-- Espacio -->
            <div style="height:20px;"></div>

            <!-- Carretera con coche -->
            <div style="font-size:40px;">
                {'&nbsp;' * i} 🏎️💨
            </div>

            <!-- Árboles -->
            <div style="font-size:30px;">
                🌳 🌲 🌳 🌲 🌳 🌲
            </div>

        </div>
        """

        pista.markdown(escena, unsafe_allow_html=True)
        time.sleep(max(0.01, delay))  # evita que sea demasiado rápido

    st.success("¡Llegaste a la meta! 🏁")

else:
    pista.markdown("## 🏎️ (Presiona el botón para moverme)")
