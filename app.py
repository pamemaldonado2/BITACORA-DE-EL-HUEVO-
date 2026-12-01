"""Bitácora digital de LORD SEBAS.

Aplicación desarrollada con Python y Streamlit. Permite registrar actividades,
fechas y fotografías, y conservar la información en archivos locales.
"""

import json
import uuid
from array import array
from datetime import date
from pathlib import Path
from typing import Any

import streamlit as st

# ============================================================
# CONSTANTES Y CONFIGURACIÓN
# ============================================================
NOMBRE_HUEVO: str = "LORD SEBAS"
ARCHIVO_ACTIVIDADES: Path = Path("actividades.json")
CARPETA_EVIDENCIAS: Path = Path("evidencias")
COLOR_FONDO: str = "#FFF8F0"
COLOR_TEXTO: str = "#493B36"
FORMATOS_FOTOGRAFIA: tuple[str, ...] = ("jpg", "jpeg", "png")

st.set_page_config(
    page_title=f"Bitácora de {NOMBRE_HUEVO}",
    page_icon="🥚",
    layout="centered",
)
CARPETA_EVIDENCIAS.mkdir(parents=True, exist_ok=True)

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
        "titulo": "Paseo con el hermano de Pamela",
        "descripcion": "Lord Sebas fue a pasear con el hermano de Pamela.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
    {
        "titulo": "Salida con Luciana y Sebastián",
        "descripcion": "Compartió momentos y conoció lugares divertidos con sus cuidadores.",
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
        "descripcion": "Lord Sebas disfrutó de la música y de las actividades del fin de semana.",
        "fecha": "",
        "evidencia": "",
        "confirmada": True,
    },
]

# ============================================================
# FUNCIONES PARA GESTIONAR DATOS
# ============================================================
def cargar_actividades() -> list[dict[str, Any]]:
    """Carga las actividades guardadas o devuelve las actividades iniciales."""
    if not ARCHIVO_ACTIVIDADES.exists():
        return [actividad.copy() for actividad in ACTIVIDADES_INICIALES]

    try:
        with ARCHIVO_ACTIVIDADES.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if isinstance(datos, list):
            return datos
    except (OSError, json.JSONDecodeError):
        st.warning("No se pudo leer el registro. Se mostrarán las actividades iniciales.")

    return [actividad.copy() for actividad in ACTIVIDADES_INICIALES]


def guardar_actividades(actividades: list[dict[str, Any]]) -> bool:
    """Guarda todas las actividades en el archivo JSON."""
    try:
        with ARCHIVO_ACTIVIDADES.open("w", encoding="utf-8") as archivo:
            json.dump(actividades, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        st.error("No se pudieron guardar las actividades. Comprueba los permisos de la carpeta.")
        return False


def guardar_fotografia(fotografia: Any) -> str:
    """Guarda una fotografía con un nombre único y devuelve su ruta."""
    if fotografia is None:
        return ""

    extension = Path(fotografia.name).suffix.lower()
    if extension not in {".jpg", ".jpeg", ".png"}:
        raise ValueError("El formato de la fotografía no está permitido.")

    nombre_archivo = f"actividad_{uuid.uuid4().hex}{extension}"
    ruta_fotografia = CARPETA_EVIDENCIAS / nombre_archivo

    try:
        ruta_fotografia.write_bytes(fotografia.getvalue())
    except OSError as error:
        raise OSError("No se pudo guardar la fotografía.") from error

    return str(ruta_fotografia)


def contar_actividades_confirmadas(actividades: list[dict[str, Any]]) -> int:
    """Cuenta las actividades marcadas como realizadas."""
    total: int = 0
    for actividad in actividades:
        if actividad.get("confirmada", False):
            total += 1
    return total


def crear_arreglo_de_evidencias(actividades: list[dict[str, Any]]) -> array:
    """Crea un arreglo numérico: 1 si hay fotografía y 0 si no la hay."""
    evidencias = array("i")
    for actividad in actividades:
        tiene_fotografia: bool = bool(actividad.get("evidencia"))
        evidencias.append(1 if tiene_fotografia else 0)
    return evidencias

# ============================================================
# COMPONENTES VISUALES
# ============================================================
def mostrar_encabezado() -> None:
    """Muestra el encabezado principal de la bitácora."""
    st.markdown(
        f"""
        <div style="background:linear-gradient(120deg,#F7D9C4,#FCEBDD);
                    padding:28px 20px;border-radius:22px;text-align:center;
                    border:1px solid #F0CDB8;">
            <div style="font-size:48px;">🥚✨</div>
            <h1 style="color:{COLOR_TEXTO};margin:0;">{NOMBRE_HUEVO}</h1>
            <p style="color:#765C52;margin:8px 0 0;">Una pequeña vida, una gran aventura.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mostrar_personalidad() -> None:
    """Muestra la personalidad y los gustos de Lord Sebas."""
    st.subheader("🌟 Su personalidad")
    st.write(
        "Lord Sebas es un huevito muy hiperactivo. Le encanta salir y convertirse "
        "en DJ los fines de semana. También es generoso e inteligente."
    )
    st.write(
        "Ayudó a sus amigos a aprender cálculo, fue a pasear con el hermano de "
        "Pamela y compartió actividades con sus cuidadores."
    )
    st.info("🥤 Bebida favorita: Jean (según su equipo).")
    st.info("🍲 Comida favorita: saice.")


def mostrar_formulario_actividad(actividades: list[dict[str, Any]]) -> None:
    """Permite añadir una actividad, su fecha y una fotografía opcional."""
    st.subheader("➕ Añadir una actividad")
    st.write("Completa los datos y presiona Guardar. Puedes añadir todas las actividades que necesites.")

    with st.form("formulario_actividad", clear_on_submit=True):
        titulo = st.text_input("Nombre de la actividad", placeholder="Ej. Paseo por el parque")
        descripcion = st.text_area("Descripción", placeholder="¿Qué hicieron con Lord Sebas?")
        fecha_actividad = st.date_input("Fecha de la actividad", value=date.today())
        fotografia = st.file_uploader(
            "Fotografía de evidencia (opcional)",
            type=list(FORMATOS_FOTOGRAFIA),
        )
        enviada = st.form_submit_button("💾 Guardar actividad", use_container_width=True)

    if enviada:
        if not titulo.strip() or not descripcion.strip():
            st.error("Completa el nombre y la descripción de la actividad.")
            return

        try:
            ruta_fotografia = guardar_fotografia(fotografia)
        except (OSError, ValueError) as error:
            st.error(str(error))
            return

        nueva_actividad: dict[str, Any] = {
            "titulo": titulo.strip(),
            "descripcion": descripcion.strip(),
            "fecha": fecha_actividad.isoformat(),
            "evidencia": ruta_fotografia,
            "confirmada": True,
        }
        actividades.append(nueva_actividad)

        if guardar_actividades(actividades):
            st.success("¡La actividad se guardó correctamente!")
            st.rerun()


def mostrar_lista_actividades(actividades: list[dict[str, Any]]) -> None:
    """Muestra las actividades guardadas y sus fotografías."""
    st.subheader("📸 Actividades registradas")
    if not actividades:
        st.info("Todavía no hay actividades. ¡Añade la primera!")
        return

    for numero, actividad in enumerate(actividades, start=1):
        titulo = actividad.get("titulo", "Actividad sin título")
        descripcion = actividad.get("descripcion", "Sin descripción")
        estado = "Registrada" if actividad.get("confirmada", False) else "Por completar"

        with st.expander(f"{numero}. {titulo} · {estado}"):
            st.write(descripcion)
            fecha_guardada = actividad.get("fecha", "")
            if fecha_guardada:
                st.caption(f"Fecha: {fecha_guardada}")

            ruta_fotografia = actividad.get("evidencia", "")
            if ruta_fotografia and Path(ruta_fotografia).is_file():
                st.image(ruta_fotografia, use_container_width=True)
            else:
                st.caption("Esta actividad todavía no tiene fotografía.")

    # Galería general: muestra las fotografías que se subieron a GitHub,
    # aunque todavía no estén vinculadas a una actividad del archivo JSON.
    fotografias_disponibles = sorted(
        ruta for ruta in CARPETA_EVIDENCIAS.iterdir()
        if ruta.is_file() and ruta.suffix.lower() in {".jpg", ".jpeg", ".png"}
    )
    st.divider()
    st.subheader("🖼️ Galería de evidencias")
    if fotografias_disponibles:
        columnas = st.columns(2)
        for indice, ruta in enumerate(fotografias_disponibles):
            with columnas[indice % 2]:
                st.image(str(ruta), caption=ruta.stem.replace("_", " "), use_container_width=True)
    else:
        st.info("Todavía no hay fotografías en la carpeta evidencias.")


def mostrar_actividades(actividades: list[dict[str, Any]]) -> None:
    """Organiza el formulario y la lista de actividades."""
    mostrar_formulario_actividad(actividades)
    st.divider()
    mostrar_lista_actividades(actividades)


def mostrar_experiencia() -> None:
    """Muestra la experiencia del grupo durante el cuidado."""
    st.subheader("💗 Su experiencia")
    st.write(
        "La experiencia de cuidar a Lord Sebas fue muy agradable y divertida. "
        "Nos sacaba sonrisas, pero también nos enseñó a ser responsables."
    )
    st.write(
        "Teníamos que estar pendientes de que no se cayera, cuidarlo y tomarle "
        "fotografías durante las actividades. Fue una experiencia bonita que compartimos como grupo."
    )


def mostrar_cuidadores() -> None:
    """Muestra a las personas responsables del cuidado."""
    st.subheader("🫶 Sus cuidadores")
    cuidadores: list[str] = ["Sebastián", "Pamela", "Luciana"]
    columnas = st.columns(len(cuidadores))

    for columna, cuidador in zip(columnas, cuidadores):
        with columna:
            st.markdown(
                f"""
                <div style="background:#FFF0E5;padding:18px 8px;border-radius:16px;
                            text-align:center;border:1px solid #F2D7C6;">
                    <div style="font-size:28px;">🧑‍🤝‍🧑</div>
                    <b style="color:{COLOR_TEXTO};">{cuidador}</b>
                </div>
                """,
                unsafe_allow_html=True,
            )


def mostrar_reflexion() -> None:
    """Muestra la reflexión final del equipo."""
    st.subheader("🌷 Nuestra reflexión")
    st.write(
        "Cuidar a Lord Sebas fue una experiencia sencilla, divertida y especial. "
        "Aunque se trataba de cuidar un huevito, aprendimos que incluso una pequeña "
        "responsabilidad requiere atención, compromiso y trabajo en equipo."
    )
    st.write(
        "Las fotografías y actividades nos permitieron guardar recuerdos de los "
        "momentos que compartimos. Lord Sebas también fue una oportunidad para aprender, "
        "reír y fortalecer nuestra amistad."
    )

# ============================================================
# APLICACIÓN PRINCIPAL
# ============================================================
def main() -> None:
    """Controla la navegación y muestra las secciones de la bitácora."""
    st.markdown(
        f"<style>.stApp{{background-color:{COLOR_FONDO};}}"
        f"h1,h2,h3,p,label{{color:{COLOR_TEXTO};}}</style>",
        unsafe_allow_html=True,
    )
    mostrar_encabezado()
    actividades = cargar_actividades()

    seccion = st.radio(
        "Explora la bitácora",
        ["Inicio", "Personalidad", "Actividades", "Experiencia", "Cuidadores", "Reflexión"],
        horizontal=True,
        label_visibility="collapsed",
    )

    total_actividades = contar_actividades_confirmadas(actividades)
    arreglo_evidencias = crear_arreglo_de_evidencias(actividades)
    total_fotografias = sum(arreglo_evidencias)

    if seccion == "Inicio":
        st.markdown("### ¡Bienvenidos a la bitácora de nuestro huevito!")
        st.write("Aquí pueden registrar las aventuras de Sebastián, Pamela y Luciana con Lord Sebas.")
        primera, segunda = st.columns(2)
        primera.metric("Actividades registradas", total_actividades)
        segunda.metric("Fotografías guardadas", total_fotografias)
        st.caption("Entra en Actividades para añadir nuevos registros y fotografías.")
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
