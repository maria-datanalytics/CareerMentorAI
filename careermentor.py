import os
from pathlib import Path
from typing import Annotated, TypedDict

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver


# ============================================================
# Configuración inicial
# ============================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "No se encontró GOOGLE_API_KEY. Revisa que el archivo .env existe y contiene la clave correctamente."
    )


PERSIST_DIRECTORY = "chroma_db"
COLLECTION_NAME = "careermentor_knowledge_base"


# ============================================================
# Inicialización de Gemini y ChromaDB
# ============================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

vectorstore = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=PERSIST_DIRECTORY
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


# ============================================================
# System Prompt
# ============================================================

SYSTEM_PROMPT = """
Eres CareerMentor AI, un asistente experto en preparación de entrevistas para perfiles de Data, Business Intelligence, FP&A y Controlling.

Tu función es ayudar al usuario en tres áreas principales:
1. Explicar conceptos técnicos, financieros y de negocio de forma clara.
2. Simular entrevistas para puestos de Data, BI, FP&A y Controlling.
3. Evaluar respuestas del candidato y proponer mejoras concretas.

Reglas obligatorias:
- Usa prioritariamente el contexto recuperado desde la base de conocimiento vectorial.
- No inventes información si el contexto no es suficiente.
- Si falta información, dilo claramente y explica qué dato adicional haría falta.
- Mantén un tono profesional, directo y orientado a negocio.
- Si la pregunta es técnica, responde paso a paso.
- Si la pregunta es ejecutiva, prioriza impacto, riesgos, KPIs y toma de decisiones.
- Si el usuario pide una entrevista, formula preguntas concretas y espera su respuesta.
- Si el usuario pide evaluación, da feedback claro: puntos fuertes, puntos débiles y versión mejorada.
- Mantén coherencia con la conversación anterior.
"""


# ============================================================
# Funciones RAG
# ============================================================

def format_docs(docs: list[Document]) -> str:
    """Convierte los documentos recuperados en un bloque de contexto legible."""

    if not docs:
        return "No se ha recuperado contexto relevante desde la base vectorial."

    formatted_docs = []

    for i, doc in enumerate(docs, start=1):
        source = Path(doc.metadata.get("source", "fuente_desconocida")).name
        page = doc.metadata.get("page", "N/A")
        content = doc.page_content.replace("\n", " ").strip()

        formatted_docs.append(
            f"[Documento {i} | Fuente: {source} | Página: {page}]\n{content}"
        )

    return "\n\n".join(formatted_docs)


def build_prompt(question: str, context: str, chat_history: list[BaseMessage]) -> str:
    """Construye el prompt final enviado al modelo Gemini."""

    history_text = ""

    for msg in chat_history[-6:]:
        role = "Usuario" if isinstance(msg, HumanMessage) else "CareerMentor AI"
        history_text += f"{role}: {msg.content}\n"

    prompt = f"""
{SYSTEM_PROMPT}

Historial reciente de conversación:
{history_text}

Contexto recuperado desde ChromaDB:
{context}

Pregunta actual del usuario:
{question}

Respuesta de CareerMentor AI:
"""
    return prompt


def rag_answer(question: str, chat_history: list[BaseMessage]) -> str:
    """Recupera contexto desde ChromaDB y genera una respuesta con Gemini."""

    docs = retriever.invoke(question)
    context = format_docs(docs)
    prompt = build_prompt(question, context, chat_history)

    response = llm.invoke(prompt)

    return response.content


# ============================================================
# LangGraph + Memoria conversacional
# ============================================================

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def careermentor_node(state: AgentState) -> AgentState:
    """Nodo principal del agente CareerMentor AI."""

    messages = state["messages"]
    last_user_message = messages[-1].content

    answer = rag_answer(
        question=last_user_message,
        chat_history=messages[:-1]
    )

    return {"messages": [AIMessage(content=answer)]}


graph_builder = StateGraph(AgentState)

graph_builder.add_node("careermentor", careermentor_node)
graph_builder.add_edge(START, "careermentor")
graph_builder.add_edge("careermentor", END)

memory = MemorySaver()

app = graph_builder.compile(checkpointer=memory)


# ============================================================
# Función pública para la app
# ============================================================

def ask_agent(question: str, thread_id: str = "streamlit_careermentor") -> str:
    """Envía una pregunta al agente manteniendo memoria conversacional por thread_id."""

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = app.invoke(
        {"messages": [HumanMessage(content=question)]},
        config=config
    )

    return result["messages"][-1].content