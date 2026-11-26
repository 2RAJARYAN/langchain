### Phase-by-Phase Breakdown

### Phase 1: Study Methodology
- How to study
    * Core concepts & mental model for LangChain workflows.
- Tools for studying
    * Reference documentation, community notebooks, and experimentation environments.

### Phase 2: Project Setup
- Project Setup
    * Environment initialization and dependency management.
- VScode
    * IDE configuration, Python extensions, and linter/formatter setup.
- UV
    * Ultra-fast Python package resolver and virtual environment manager (`uv venv`, `uv pip install`).
- OpenAI key
    * API authentication, `.env` file configuration, and secret management.

### Phase 3: Data Preparation (RAG Ingestion Pipeline)
- Data preparation
    * Raw data staging for retrieval-augmented generation.
- Load
    * Document loaders (e.g., `PyPDFLoader`, `TextLoader`, `DirectoryLoader`, Web scrapers).
- Split
    * Text chunking strategies (e.g., `RecursiveCharacterTextSplitter`, chunk size, chunk overlap).
- Embed
    * Generating dense vector representations (e.g., `OpenAIEmbeddings`, `HuggingFaceEmbeddings`).
- Store
    * Vector databases and index construction (e.g., Chroma, FAISS, Pinecone, Qdrant).

### Phase 4: Tool Preparation
- Tool preparation
    * Defining functions the model can call dynamically.
- Tool creation
    * Custom tools using `@tool` decorator, search tools, API wrappers, and retrieval tools connecting back to vector stores.

### Phase 5: Agent Preparation
- Agent Preparation
    * Designing autonomous decision-making loops.
- Prompts
    * Dynamic prompt templates (`ChatPromptTemplate`, user turn templates).
- System prompts
    * Defining agent persona, constraints, behavioral guidelines, and format instructions.
- Sub Agent
    * Specialized secondary agents handling focused sub-tasks (e.g., data retriever, summarizer, fact checker).
- Agent
    * Master orchestrator combining LLM, toolset, memory, and routing logic (e.g., ReAct, Tool-calling agents).

### Phase 6: User Interface (UI)
- UI
    * Front-facing client application.
- Streamlit Integration
    * Building chat interfaces using `st.chat_message`, `st.chat_input`, session state tracking, and streaming tokens.

### Phase 7: RAG Concluded
- RAG Concluded
    * Full end-to-end integration: User Query $\rightarrow$ Agent Decision $\rightarrow$ Vector Search Retrieval $\rightarrow$ Synthesis $\rightarrow$ UI Delivery.