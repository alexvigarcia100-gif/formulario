import streamlit as st

st.title = ("Formulario de registro estudiantil IP-2026")


nombre = st.text_input("Nombre completo")
edad = st.number_input("Edad", min_value = 0, max_value = 85)
carrera = st.selectbox("Carrera", ["Ingenieria en computacion", "Diseño Web", "Tecnico en informatica",])
comentario = st.text_area("Comentario adicional(opcional)")

if st.button("**Enviar**"):
    st.write("**Datos registrados**: ")
    st.write(f"**Nombre completo**: {nombre}")
    st.write(f"**Edad completa**: {edad}")
    st.write(f"**Carrera seleccionada**: {carrera}")
    st.write(f"**Comentario**: {comentario}")
    st.success("**Formulario enviado con exito**")







