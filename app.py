import json
from array import array
from datetime import date
from pathlib import Path
from typing import Any

import streamlit as st

# ============================================================
# CONSTANTES Y CONFIGURACIÓN
# ============================================================
NOMBRE_HUEVO = "LORD SEBAS"
ARCHIVO_ACTIVIDADES = Path("actividades.json")
CARPETA_EVIDENCIAS = Path("evidencias")
COLOR_FONDO = "#FFF8F0"
COLOR_TEXTO = "#493B36"

st.set_page_config(
    page_title="Bitácora de Lord Sebas",
    page_icon="🥚",
    layout="centered",
)

CARPETA_EVIDENCIAS.mkdir(exist_ok=True)


# ============================================================
# DATOS INICIALES
# ============================================================
ACTIVIDADES_INICIALES: list[dict[str, Any]] = [
    {
        "titulo": "Ayudante de cálculo",
        "descripcion": "Lord Sebas acompañó al grupo mientras ayudaban a sus amigos a aprender cálculo.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
    {
        "titulo": "Paseo con el perro de Pamela",
        "descripcion": "Salió a pasear y acompañó a Pamela con su perro.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
    {
        "titulo": "Salida con Luciana y Sebastián",
        "descripcion": "Conoció lugares divertidos y compartió momentos con sus cuidadores.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
    {
        "titulo": "Visita a la clase de programación",
        "descripcion": "Acompañó al grupo mientras realizaba tareas y actividades de programación.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
    {
        "titulo": "DJ de fin de semana",
        "descripcion": "Según su personalidad, Lord Sebas disfruta la música y las salidas de fin de semana.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
]


# ============================================================
# FUNCIONES DE DATOS
# ============================================================
def cargar_actividades() -> list[dict[str, Any]]:
    """Lee las actividades guardadas o devuelve los datos iniciales."""
    if not ARCHIVO_ACTIVIDADES.exists():
        return ACTIVIDADES_INICIALES.copy()

    try:
        with ARCHIVO_ACTIVIDADES.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if isinstance(datos, list):
            return datos
    except (OSError, json.JSONDecodeError):
        st.warning("No se pudo leer el registro. Se mostrarán los datos iniciales.")

    return ACTIVIDADES_INICIALES.copy()


def guardar_actividades(actividades: list[dict[str, Any]]) -> None:
    """Guarda la lista completa de actividades en un archivo JSON."""
    with ARCHIVO_ACTIVIDADES.open("w", encoding="utf-8") as archivo:
        json.dump(actividades, archivo, ensure_ascii=False, indent=4)


def guardar_fotografia(fotografia: Any, nombre: str) -> str:
    """Guarda una fotografía y devuelve su ruta."""
    if fotografia is None:
        return ""

    ruta_foto = CARPETA_EVIDENCIAS / nombre
    ruta_foto.write_bytes(fotografia.getvalue())
    return str(ruta_foto)


def contar_actividades_confirmadas(actividades: list[dict[str, Any]]) -> int:
    """Cuenta las actividades registradas como realizadas."""
    total = 0
    for actividad in actividades:
        if actividad.get("confirmada", False):
            total += 1
    return total


def crear_arreglo_de_evidencias(actividades: list[dict[str, Any]]) -> array:
    """Crea un arreglo numérico con 1 si hay foto y 0 si no la hay."""
    evidencias = array("i")
    for actividad in actividades:
        tiene_foto = bool(actividad.get("evidencia"))
        evidencias.append(1 if tiene_foto else 0)
    return evidencias


# ============================================================
# COMPONENTES VISUALES
# ============================================================
def mostrar_encabezado() -> None:
    """Muestra el título principal de la bitácora."""
    st.markdown(
        """
        <div style="
            background: linear-gradient(120deg, #F7D9C4, #FCEBDD);
            padding: 28px 20px;
            border-radius: 22px;
            text-align: center;
            border: 1px solid #F0CDB8;
        ">
            <div style="font-size: 48px;">🥚✨</div>
            <h1 style="color:#493B36; margin:0;">LORD SEBAS</h1>
            <p style="color:#765C52; margin:8px 0 0;">
                Una pequeña vida, una gran aventura.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mostrar_personalidad() -> None:
    """Muestra la personalidad y los gustos de Lord Sebas."""
    st.subheader("🌟 Su personalidad")
    st.write(
        "Lord Sebas es un huevito muy hiperactivo. Le encanta salir de joda "
        "y convertirse en DJ los fines de semana. También es generoso e inteligente."
    )
    st.write(
        "Ayudó a sus amigos a aprender cálculo, acompañó a Pamela a pasear "
        "a su perro, salió a lugares divertidos con Luciana y Sebastián y "
        "se entretuvo en las clases de programación."
    )
    st.info("🥤 Bebida favorita: Jean (según su equipo).")
    st.info("🍲 Comida favorita: saice.")
    st.caption(
        "Está muy agradecido porque superó todas las pruebas y cuidados "
        "que realizaron durante el proyecto."
    )


def mostrar_actividades(actividades: list[dict[str, Any]]) -> None:
    """Muestra el registro y el formulario para agregar actividades."""
    st.subheader("📸 Sus actividades")
    st.write("Aquí pueden registrar cada aventura y adjuntar su fotografía.")

    for numero, actividad in enumerate(actividades, start=1):
        estado = "Registrada" if actividad.get("confirmada", False) else "Por completar"
        with st.expander(f"{numero}. {actividad['titulo']} · {estado}"):
            st.write(actividad["descripcion"])
            if actividad.get("fecha"):
                st.caption(f"Fecha: {actividad['fecha']}")
            ruta_foto = actividad.get("evidencia", "")
            if ruta_foto and Path(ruta_foto).exists():
                st.image(ruta_foto, use_container_width=True)
            elif actividad.get("confirmada", False):
                st.caption("Todavía falta adjuntar la fotografía de esta actividad.")

    st.markdown("#### Agregar una nueva actividad")
    with st.form("formulario_actividad", clear_on_submit=True):
        titulo = st.text_input("Nombre de la actividad")
        descripcion = st.text_area("¿Qué hicieron con Lord Sebas?")
        fecha_actividad = st.date_input("Fecha", value=date.today())
        fotografia = st.file_uploader(
            "Fotografía de evidencia",
            type=["jpg", "jpeg", "png"],
        )
        enviada = st.form_submit_button("Guardar actividad")

        if enviada:
            if not titulo.strip() or not descripcion.strip():
                st.error("Completa el nombre y la descripción de la actividad.")
            else:
                nombre_foto = ""
                if fotografia is not None:
                    nombre_seguro = f"actividad_{len(actividades) + 1}_{fotografia.name}"
                    nombre_foto = guardar_fotografia(fotografia, nombre_seguro)

                nueva_actividad = {
                    "titulo": titulo.strip(),
                    "descripcion": descripcion.strip(),
                    "fecha": fecha_actividad.isoformat(),
                    "evidencia": nombre_foto,
                    "confirmada": True,
                }
                actividades.append(nueva_actividad)
                guardar_actividades(actividades)
                st.success("¡La actividad se guardó en la bitácora!")
                st.rerun()


def mostrar_experiencia() -> None:
    """Muestra la experiencia del grupo durante el cuidado."""
    st.subheader("💗 Su experiencia")
    st.write(
        "La experiencia de cuidar a Lord Sebas fue muy agradable y divertida. "
        "Nos sacaba sonrisas, pero también nos enseñó a ser responsables."
    )
    st.write(
        "Teníamos que estar pendientes de que no se cayera, cuidarlo y "
        "tomarle fotografías durante las actividades. Fue una experiencia "
        "bonita que compartimos como grupo."
    )


def mostrar_cuidadores() -> None:
    """Muestra a las personas responsables del cuidado."""
    st.subheader("🫶 Sus cuidadores")
    cuidadores = ["Sebastián", "Pamela", "Luciana"]
    columnas = st.columns(len(cuidadores))

    for columna, cuidador in zip(columnas, cuidadores):
        with columna:
            st.markdown(
                f"""
                <div style="
                    background:#FFF0E5; padding:18px 8px;
                    border-radius:16px; text-align:center;
                    border:1px solid #F2D7C6;
                ">
                    <div style="font-size:28px;">🧑‍🤝‍🧑</div>
                    <b style="color:#493B36;">{cuidador}</b>
                </div>
                """,
                unsafe_allow_html=True,
            )


def mostrar_reflexion() -> None:
    """Muestra la reflexión final del equipo."""
    st.subheader("🌷 Nuestra reflexión")
    st.write(
        "Cuidar a Lord Sebas fue una experiencia sencilla, divertida y especial. "
        "Aunque se trataba de cuidar un huevito, aprendimos que incluso una "
        "pequeña responsabilidad requiere atención, compromiso y trabajo en equipo."
    )
    st.write(
        "Las fotografías y actividades nos permitieron guardar recuerdos "
        "de los momentos que compartimos. Al final, Lord Sebas no solo fue "
        "nuestro huevito: también fue una excusa para aprender, reír y "
        "fortalecer nuestra amistad."
    )


# ============================================================
# APLICACIÓN PRINCIPAL
# ============================================================
def main() -> None:
    """Controla la navegación y presenta las secciones de la bitácora."""
    st.markdown(
        f"""
        <style>
        .stApp {{ background-color: {COLOR_FONDO}; }}
        h1, h2, h3, p, label {{ color: {COLOR_TEXTO}; }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    mostrar_encabezado()
    actividades = cargar_actividades()

    st.write("")
    seccion = st.radio(
        "Explora la bitácora",
        [
            "Inicio",
            "Personalidad",
            "Actividades",
            "Experiencia",
            "Cuidadores",
            "Reflexión",
        ],
        horizontal=True,
        label_visibility="collapsed",
    )

    total_actividades = contar_actividades_confirmadas(actividades)
    arreglo_evidencias = crear_arreglo_de_evidencias(actividades)
    total_fotos = sum(arreglo_evidencias)

    if seccion == "Inicio":
        st.markdown("### ¡Bienvenidos a la bitácora de nuestro huevito!")
        st.write(
            "Durante casi dos meses, Sebastián, Pamela y Luciana "
            "acompañaron a Lord Sebas en distintas actividades."
        )
        primera, segunda = st.columns(2)
        primera.metric("Actividades registradas", total_actividades)
        segunda.metric("Fotografías guardadas", total_fotos)
        st.caption(
            "Completen las actividades y agreguen sus fotografías para "
            "tener más de 10 evidencias reales en la bitácora."
        )
        st.success("Estado de Lord Sebas: ¡superó todas las pruebas!")
    elif seccion == "Personalidad":
        mostrar_personalidad()
    elif seccion == "Actividades":
        mostrar_actividades(actividades)
    elif seccion == "Experiencia":
        mostrar_experiencia()
    elif seccion == "Cuidadores":
        mostrar_cuidadores()
    else:
        mostrar_reflexion()

    st.divider()
    st.caption("🥚 LORD SEBAS · Bitácora creada con Python y Streamlit")


if __name__ == "__main__":
    main()
