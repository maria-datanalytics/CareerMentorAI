import uuid
import streamlit as st

from careermentor import ask_agent


# ============================================================
# Configuración de la página
# ============================================================

st.set_page_config(
    page_title="CareerMentor AI",
    page_icon="🎯",
    layout="centered"
)


# ============================================================
# Estado de sesión
# ============================================================

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:
    st.title("🎯 CareerMentor AI")

    st.markdown(
        """
        Asistente IA para preparar entrevistas de:

        - FP&A
        - Controlling
        - Business Intelligence
        - Data Analytics
        - Inteligencia Artificial
        """
    )

    st.divider()

    st.markdown("### 📚 Base de conocimiento")
    st.markdown(
        """
        ✅ Finanzas y negocio  
        ✅ Data Analytics y BI  
        ✅ IA, RAG y Microsoft Fabric  
        ✅ Casos prácticos de entrevista  
        """
    )

    st.divider()

    st.markdown("### ⚙️ Arquitectura")
    st.markdown(
        """
        - **LLM:** Gemini 2.5 Flash  
        - **Embeddings:** Gemini Embedding 001  
        - **Vector DB:** ChromaDB  
        - **Framework:** LangChain  
        - **Agente:** LangGraph  
        """
    )

    st.divider()

    if st.button("🔄 Nueva conversación"):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()


# ============================================================
# Cabecera principal
# ============================================================

st.title("🎯 CareerMentor AI")

st.markdown(
    """
    Asistente conversacional basado en **RAG + Gemini + ChromaDB + LangGraph**
    para preparar entrevistas de **FP&A, Controlling, BI, Data Analytics e IA**.
    """
)

st.caption("Haz preguntas, simula entrevistas o pide feedback sobre tus respuestas.")


# ============================================================
# Mensaje inicial
# ============================================================

if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(
            """
            Hola, soy **CareerMentor AI**.

            Puedo ayudarte a:

            - Explicar conceptos financieros o técnicos.
            - Simular entrevistas.
            - Evaluar tus respuestas.
            - Resolver casos prácticos de negocio.

            Por ejemplo:  
            **¿Qué es el EBITDA y cómo lo explicarías en una entrevista?**
            """
        )


# ============================================================
# Historial del chat
# ============================================================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ============================================================
# Entrada del usuario
# ============================================================

user_question = st.chat_input("Escribe tu pregunta...")

if user_question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        with st.spinner("CareerMentor AI está pensando..."):
            try:
                response = ask_agent(
                    question=user_question,
                    thread_id=st.session_state.thread_id
                )

                st.markdown(response)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            except Exception as e:
                error_text = str(e)

                if "RESOURCE_EXHAUSTED" in error_text or "429" in error_text:
                    st.warning(
                        "⚠️ Se ha alcanzado temporalmente la cuota gratuita de Gemini.\n\n"
                        "Espera aproximadamente un minuto y vuelve a intentarlo."
                    )
                else:
                    st.error(
                        "Ha ocurrido un error al generar la respuesta.\n"
                        "Revisa que la API Key, ChromaDB y las dependencias estén correctamente configuradas."
                    )
                    st.exception(e)