# LLM RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot powered by a local Large Language Model (LLM) and vector search. This application allows users to upload documents and chat with an AI assistant that provides answers based on the content of those documents.

## Features

- **Document Upload & Processing**: Support for multiple file formats including PDF, DOCX, XLSX, and TXT files
- **Intelligent Chunking**: Automatic text splitting using recursive character splitting for optimal retrieval
- **Vector Search**: Fast similarity search using embeddings stored in ChromaDB
- **Local LLM Integration**: Uses Qwen3-4B-Instruct model served via vLLM for privacy and offline capability
- **Web Interface**: Clean Streamlit-based UI for easy interaction
- **Persistent Storage**: Document embeddings and metadata stored locally in vector database

## Tech Stack

### Core Components
- **Language Model**: Qwen3-4B-Instruct-2507 (4B parameters, instruction-tuned)
- **LLM Server**: vLLM (high-performance inference engine)
- **Embeddings**: BAAI/bge-small-en-v1.5 via Sentence Transformers
- **Vector Database**: ChromaDB (persistent, local storage)
- **Text Processing**: LangChain (RecursiveCharacterTextSplitter)
- **Web Framework**: Streamlit

### Dependencies
- Python 3.10+
- CUDA-compatible GPU (recommended for model inference)
- Conda environment management

### Libraries
- `vllm==0.12.0` - LLM inference server
- `streamlit==1.53.0` - Web UI framework
- `sentence-transformers==5.2.0` - Text embeddings
- `chromadb==1.4.1` - Vector database
- `langchain==0.2.16` - Text processing utilities
- Document loaders: `pypdf`, `python-docx`, `pandas`, `openpyxl`

## How It Works

### Architecture Overview

The chatbot follows a typical RAG pipeline with the following components:

1. **Document Ingestion Pipeline**
2. **Retrieval System**
3. **Generation Engine**
4. **Web Interface**

### Detailed Flow

#### 1. Document Ingestion
When a user uploads documents through the sidebar:

1. **File Upload**: User selects and uploads files (PDF, DOCX, XLSX, TXT)
2. **Document Loading**: Appropriate loader extracts text content:
   - PDF: Uses pypdf to extract text from pages
   - DOCX: Uses python-docx to read document content
   - XLSX: Uses pandas/openpyxl to read spreadsheet data
   - TXT: Direct file reading
3. **Text Chunking**: Raw text is split into smaller chunks (500 characters with 100 character overlap) using LangChain's RecursiveCharacterTextSplitter
4. **Embedding Generation**: Each chunk is converted to a vector embedding using the BAAI/bge-small-en-v1.5 model
5. **Vector Storage**: Embeddings, original text chunks, and metadata (source file) are stored in ChromaDB

#### 2. Query Processing
When a user asks a question:

1. **Query Embedding**: The user's question is converted to a vector embedding using the same embedding model
2. **Similarity Search**: The query embedding is compared against all document embeddings in ChromaDB using cosine similarity
3. **Document Retrieval**: Top 5 most similar document chunks are retrieved as context
4. **Prompt Construction**: A prompt is built containing:
   - System message: "You are a helpful assistant. Answer strictly based on the provided context."
   - Context: Concatenated retrieved document chunks
   - User question

#### 3. Response Generation
1. **LLM Inference**: The constructed prompt is sent to the vLLM server running the Qwen3-4B-Instruct model
2. **Text Generation**: The model generates a response based on the context and question
3. **Response Display**: The generated answer is displayed in the chat interface

#### 4. Conversation Management
- Chat history is maintained in Streamlit's session state
- Each conversation turn is displayed with user/assistant roles
- Previous messages provide additional context for follow-up questions

### Key Technical Details

- **Model Serving**: vLLM provides OpenAI-compatible API endpoints, allowing the chatbot to interact with the LLM as if it were a remote API
- **Embedding Model**: BAAI/bge-small-en-v1.5 is optimized for retrieval tasks and provides high-quality semantic embeddings
- **Vector Search**: ChromaDB uses HNSW (Hierarchical Navigable Small World) algorithm for efficient approximate nearest neighbor search
- **Chunking Strategy**: Recursive character splitting preserves sentence and paragraph boundaries while ensuring chunks fit within token limits
- **Privacy**: All processing happens locally - no data is sent to external services

## Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Conda or Miniconda installed
- CUDA-compatible GPU (optional but recommended for performance)
- At least 8GB RAM, 16GB+ recommended

### Quick Start

1. **Clone and navigate to the repository**:
   ```bash
   cd /path/to/llm-rag-chatbot
   ```

2. **Run the setup script**:
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

   The script will:
   - Create a conda environment named "chatbot"
   - Install all required dependencies
   - Download the Qwen3-4B-Instruct-2507 model (if not present)
   - Start the vLLM server on port 8001
   - Launch the Streamlit web interface on port 8000

3. **Access the application**:
   - Web UI: http://localhost:8000
   - LLM API: http://localhost:8001 (vLLM OpenAI-compatible endpoint)

### Manual Setup (Alternative)

If you prefer manual setup:

1. **Create conda environment**:
   ```bash
   conda create -n chatbot python=3.10 -y
   conda activate chatbot
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the model**:
   ```bash
   python set_up.py
   ```

4. **Configure environment variables** (create `.env` file):
   ```env
   DEVICE=0  # GPU device ID
   LLM_MODEL_NAME=Qwen3-4B-Instruct-2507
   LLM_DOMAIN=http://localhost:8001
   LLM_TEMPERATURE=0.0
   EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
   CHROMA_DIR=./data/vectordb
   ```

5. **Start vLLM server**:
   ```bash
   CUDA_VISIBLE_DEVICES=0 python -m vllm.entrypoints.openai.api_server \
     --model ./model/Qwen3-4B-Instruct-2507 \
     --served-model-name Qwen3-4B-Instruct-2507 \
     --port 8001 \
     --gpu-memory-utilization 0.8 \
     --max-model-len 1000
   ```

6. **Start the web application**:
   ```bash
   streamlit run app/main.py --server.port 8000
   ```

## Usage

### Basic Workflow

1. **Upload Documents**: Use the sidebar to upload PDF, DOCX, XLSX, or TXT files
2. **Wait for Processing**: The system will automatically process and index the documents
3. **Start Chatting**: Ask questions in the chat interface about your uploaded documents
4. **Get Contextual Answers**: The AI will provide answers based on the content of your documents

### Example Use Cases

- **Research Assistant**: Upload research papers and ask questions about specific topics
- **Document Q&A**: Upload manuals, guides, or documentation and get instant answers
- **Knowledge Base**: Build a personal knowledge base from various document sources
- **Code Documentation**: Upload API docs or code comments and ask technical questions

### Tips for Best Results

- **Document Quality**: Ensure uploaded documents have clear, well-structured text
- **Question Specificity**: Ask specific questions rather than vague queries
- **Context Relevance**: Upload documents that are relevant to your questions
- **Chunk Size**: The system uses 500-character chunks; very long documents may need multiple uploads

## Project Structure

```
llm-rag-chatbot/
├── app/
│   ├── main.py                 # Streamlit application entry point
│   ├── extensions.py           # Configuration management
│   ├── utils.py                # Utility functions (prompt building)
│   ├── chatbot/
│   │   ├── chat_engine.py      # Main chat logic orchestration
│   │   └── llm_client.py       # vLLM API client
│   ├── rag/
│   │   ├── ingest.py           # Document ingestion pipeline
│   │   ├── retriever.py        # Vector search and retrieval
│   │   ├── chunking/
│   │   │   └── text_splitter.py # Text chunking utilities
│   │   ├── embedding/
│   │   │   └── embedder.py     # Text embedding generation
│   │   ├── loaders/            # Document format loaders
│   │   │   ├── pdf_loader.py
│   │   │   ├── docx_loader.py
│   │   │   ├── xlsx_loader.py
│   │   └── └── txt_loader.py
│   │   └── vectorstore/
│   │       └── chroma_store.py # ChromaDB integration
│   └── ui/
│       ├── chat_panel.py       # Chat interface component
│       ├── sidebar.py          # Document upload component
│       └── state.py            # Session state management
├── data/
│   ├── raw/                    # Uploaded document storage
│   └── vectordb/               # ChromaDB persistence directory
├── log/                        # Application logs
├── model/                      # Downloaded LLM models
│   └── Qwen3-4B-Instruct-2507/
├── .env                        # Environment configuration
├── requirements.txt            # Python dependencies
├── run.sh                      # Automated setup and launch script
└── set_up.py                   # Model download script
```

## Configuration

The application uses environment variables for configuration. Key settings:

- `DEVICE`: GPU device ID for CUDA (default: 1)
- `LLM_MODEL_NAME`: Name of the served model
- `LLM_DOMAIN`: vLLM server URL
- `LLM_TEMPERATURE`: Generation temperature (0.0 = deterministic)
- `EMBEDDING_MODEL`: Sentence transformer model for embeddings
- `CHROMA_DIR`: Directory for ChromaDB persistence

## Troubleshooting

### Common Issues

1. **CUDA Out of Memory**: Reduce `gpu-memory-utilization` in run.sh or use a smaller model
2. **Port Conflicts**: Change ports in run.sh if 8000/8001 are in use
3. **Model Download Issues**: Check internet connection and HuggingFace access
4. **Import Errors**: Ensure conda environment is activated and dependencies are installed

### Logs
- vLLM logs: `./log/vllm.log`
- Application logs: `./log/app.log`
- Installation logs: `./log/install.log`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Qwen Team** for the Qwen3-4B-Instruct model
- **vLLM Team** for the high-performance inference engine
- **ChromaDB** for the vector database
- **Sentence Transformers** for embedding models
- **Streamlit** for the web framework