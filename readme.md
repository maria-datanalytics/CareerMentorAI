# 🎯 CareerMentor AI

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-orange)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-purple)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent-red)

> **CareerMentor AI** es un asistente conversacional basado en
> Inteligencia Artificial diseñado para preparar entrevistas técnicas de
> **FP&A, Controlling, Business Intelligence, Data Analytics e IA**
> mediante una arquitectura **Retrieval-Augmented Generation (RAG)**.

------------------------------------------------------------------------

## 📌 Objetivos

-   Explicar conceptos financieros, analíticos y tecnológicos.
-   Simular entrevistas técnicas.
-   Evaluar respuestas del candidato.
-   Responder utilizando una base documental propia.
-   Mantener memoria conversacional entre preguntas.

------------------------------------------------------------------------

# 🚀 Tecnologías utilizadas

| Tecnología | Uso |
|------------|-----|
| Python | Desarrollo |
| Gemini 2.5 Flash | Modelo de lenguaje (LLM) |
| Gemini Embeddings | Generación de embeddings |
| LangChain | Orquestación del sistema RAG |
| LangGraph | Agente con memoria conversacional |
| ChromaDB | Base de datos vectorial |
| PyPDF | Carga de documentos PDF |
| RecursiveCharacterTextSplitter | División de documentos en chunks |
| python-dotenv | Gestión de variables de entorno |

------------------------------------------------------------------------

# 🏗 Arquitectura

``` text
                PDFs
                  │
                  ▼
            PyPDFLoader
                  │
                  ▼
   RecursiveCharacterTextSplitter
                  │
                  ▼
        Gemini Embeddings
                  │
                  ▼
             ChromaDB
                  │
                  ▼
             Retriever
                  │
                  ▼
      Contexto + Prompt
                  │
                  ▼
        Gemini 2.5 Flash
                  │
                  ▼
             LangGraph
                  │
                  ▼
          CareerMentor AI
```

------------------------------------------------------------------------

# 📂 Estructura del proyecto

``` text
CareerMentorAI/
│
├── docs/
│   ├── Documento1.pdf
│   ├── Documento2.pdf
│   ├── Documento3.pdf
│   └── Documento4.pdf
│
├── chroma_db/
├── notebook.ipynb
├── .env
├── requirements.txt
└── README.md
```

------------------------------------------------------------------------

# 📚 Base de conocimiento

La base documental está formada por cuatro documentos propios:

### Documento 1 -- Fundamentos de Negocio y Finanzas

-   Estados financieros
-   EBITDA
-   Forecast
-   Budget
-   Working Capital
-   KPIs
-   Ratios
-   Controller y CFO
-   Casos financieros

### Documento 2 -- Data Analytics y Business Intelligence

-   Excel
-   SQL
-   Python
-   Power BI
-   Power Query
-   Modelado de datos
-   Calidad del dato
-   Storytelling
-   APIs
-   Dashboards

### Documento 3 -- Inteligencia Artificial y Microsoft Fabric

-   IA
-   Machine Learning
-   Deep Learning
-   LLMs
-   Embeddings
-   RAG
-   ChromaDB
-   Microsoft Fabric
-   Arquitectura Medallion
-   OneLake
-   Prompt Engineering
-   Agentes IA
-   MCP

### Documento 4 -- Casos prácticos

Incluye casos reales sobre:

-   FP&A
-   Controlling
-   Business Intelligence
-   Microsoft Fabric
-   Machine Learning
-   Dashboards
-   Sistemas RAG
-   Comunicación con Dirección

------------------------------------------------------------------------

# ⚙ Funcionamiento

1.  Se cargan los documentos PDF.
2.  Se dividen en fragmentos (*chunks*).
3.  Se generan embeddings.
4.  Se almacenan en ChromaDB.
5.  El usuario realiza una pregunta.
6.  Se recupera el contexto más relevante.
7.  Gemini genera una respuesta fundamentada.
8.  LangGraph mantiene la memoria conversacional.

------------------------------------------------------------------------

# 💬 Funcionalidades

-   Explicación de conceptos.
-   Simulación de entrevistas.
-   Evaluación de respuestas.
-   Casos prácticos.
-   Respuestas basadas en documentos.
-   Memoria por conversación.

------------------------------------------------------------------------

# ▶ Instalación

``` bash
git clone <URL_DEL_REPOSITORIO>

cd CareerMentorAI

python -m venv venv

source venv/bin/activate
```

Windows:

``` powershell
venv\Scripts\activate
```

Instalar dependencias:

``` bash
pip install -r requirements.txt
```

Crear un archivo `.env`

``` text
GOOGLE_API_KEY=TU_API_KEY
```

Ejecutar el notebook y construir la base vectorial.

------------------------------------------------------------------------

# 🧪 Ejemplos

### Explicar un concepto

> ¿Qué es el EBITDA?

### Simular entrevista

> Hazme una entrevista para un puesto de FP&A.

### Evaluar una respuesta

> Evalúa mi respuesta como si fueras un recruiter.

### Resolver un caso

> Tengo una caída del EBITDA del 18 %. ¿Cómo lo analizarías?

------------------------------------------------------------------------

# 🎯 Decisiones de diseño

-   Se utiliza RAG para reducir alucinaciones.
-   La información procede de documentación propia.
-   Los documentos se indexan en ChromaDB.
-   LangGraph mantiene memoria entre preguntas.
-   El conocimiento está organizado por dominios funcionales.

------------------------------------------------------------------------

# ⚠ Limitaciones

-   Depende de la cuota de la API de Gemini.
-   El conocimiento se limita a la documentación indexada.
-   La calidad de las respuestas depende de la calidad de la base
    documental.

------------------------------------------------------------------------

# 🔮 Mejoras futuras

-   Interfaz web con Streamlit.
-   Integración con SharePoint.
-   Incorporación de nuevas fuentes documentales.
-   Soporte para múltiples usuarios.
-   Evaluación automática mediante rúbricas.
-   Despliegue en la nube.

------------------------------------------------------------------------

# 👤 Autor

**María Monedero**

Proyecto desarrollado como trabajo final del Máster en Inteligencia
Artificial Generativa.

El objetivo del proyecto es demostrar cómo una arquitectura RAG puede
transformar documentación empresarial en un asistente conversacional
capaz de ayudar a preparar entrevistas técnicas con respuestas
fundamentadas en conocimiento propio.