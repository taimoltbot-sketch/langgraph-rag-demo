# LangGraph Advanced RAG Demo (2026 Spec)

This project implements a self-correcting RAG (Retrieval-Augmented Generation) system using **LangGraph** and **LCEL**.

## System Architecture
The system follows a `StateGraph` pattern:
1. **Retrieve**: Fetch relevant documents based on the query.
2. **Grade**: Evaluate the relevance of retrieved documents.
3. **Rewrite**: If documents are irrelevant, rewrite the query and retry.
4. **Generate**: Produce the final answer once high-quality context is obtained.

## Features
- **Self-Correction Loop**: Automatically handles poor retrieval results.
- **Stateful Execution**: Uses `TypedDict` for clean state management.
- **LCEL Integration**: Built with LangChain Expression Language for future-proof scalability.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the main demo:
   ```bash
   python main.py
   ```
3. Run tests:
   ```bash
   python test_rag.py
   ```

## 2026 Compliance
- Uses strictly typed states.
- Modular node design for easy swapping of LLMs/VectorDBs.
- Native support for asynchronous execution (via `ainvoke`/`astream`).
