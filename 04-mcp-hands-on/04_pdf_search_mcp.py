"""
EXAMPLE 4: PDF Semantic Search MCP Server
==========================================

This is a real-world MCP server that:
  1. Loads PDF files and extracts their text
  2. Stores the text in ChromaDB (a vector database)
  3. Lets the AI search documents using semantic (meaning-based) search

This example is based on mcp-training/example3 (pdf_chromadb_server.py).

What you'll learn:
  - Integrating external libraries (PyPDF2, ChromaDB)
  - Building a real-world use case
  - How semantic search differs from keyword search
  - Error handling for file operations

Run:
  python 04_pdf_search_mcp.py

Then ask the AI:
  "Load the file at C:/path/to/document.pdf"
  "Search for information about security policies"
  "How many documents are loaded?"

Prerequisites:
  pip install fastmcp chromadb PyPDF2
"""

from fastmcp import FastMCP
import chromadb
from PyPDF2 import PdfReader
import os
import asyncio

# ============================================================================
# SERVER SETUP
# ============================================================================

mcp = FastMCP("PDF Search MCP Server")

# Initialize ChromaDB — an in-memory vector database
# It automatically converts text into "embeddings" (numerical representations)
# and enables semantic search (finding text by meaning, not just keywords)
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="pdf_documents")


# ============================================================================
# TOOL 1: Load a PDF
# ============================================================================

@mcp.tool()
def load_pdf(file_path: str) -> dict:
    """
    Load a PDF file into the search engine.
    
    Extracts text from each page and stores it in ChromaDB for
    semantic search. You must load PDFs before you can search them.
    
    Args:
        file_path: Full path to the PDF file on disk.
                   Example: "C:/Users/docs/report.pdf"
    
    Returns:
        Status message with number of pages loaded.
    """
    # Validate file exists
    if not os.path.exists(file_path):
        return {
            "status": "error",
            "message": f"File not found: {file_path}",
            "hint": "Make sure the file path is correct and the file exists."
        }
    
    # Validate it's a PDF
    if not file_path.lower().endswith(".pdf"):
        return {
            "status": "error",
            "message": "File must be a PDF (.pdf extension)"
        }
    
    try:
        # Read the PDF
        reader = PdfReader(file_path)
        file_name = os.path.basename(file_path)
        
        # Extract text from each page
        documents = []
        ids = []
        metadatas = []
        
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():  # Only store non-empty pages
                documents.append(text)
                ids.append(f"{file_name}_page_{i+1}")
                metadatas.append({
                    "file_name": file_name,
                    "page": i + 1,
                    "total_pages": len(reader.pages)
                })
        
        if not documents:
            return {
                "status": "warning",
                "message": f"No readable text found in {file_name}. The PDF might be image-based."
            }
        
        # Store in ChromaDB (automatically creates embeddings)
        collection.add(
            documents=documents,
            ids=ids,
            metadatas=metadatas
        )
        
        return {
            "status": "success",
            "message": f"Loaded '{file_name}' — {len(documents)} pages indexed",
            "file": file_name,
            "pages_loaded": len(documents),
            "total_pages": len(reader.pages)
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error reading PDF: {str(e)}"
        }


# ============================================================================
# TOOL 2: Search documents
# ============================================================================

@mcp.tool()
def search_documents(query: str, num_results: int = 3) -> dict:
    """
    Search loaded PDFs using semantic search.
    
    Finds pages that are related to your query by MEANING,
    not just keyword matching. For example, searching for
    "compensation" would also find pages about "salary" and "pay".
    
    Args:
        query: What you're looking for, in natural language.
               Example: "What are the password requirements?"
        num_results: How many matching pages to return (default: 3).
    
    Returns:
        The most relevant pages matching your query.
    """
    # Check if any documents are loaded
    count = collection.count()
    if count == 0:
        return {
            "status": "empty",
            "message": "No documents loaded yet. Use load_pdf to load a PDF first.",
            "hint": 'Example: load_pdf("C:/path/to/document.pdf")'
        }
    
    try:
        # Perform semantic search
        results = collection.query(
            query_texts=[query],
            n_results=min(num_results, count)
        )
        
        # Format results for readability
        formatted = []
        for i in range(len(results["ids"][0])):
            content = results["documents"][0][i]
            formatted.append({
                "rank": i + 1,
                "file": results["metadatas"][0][i]["file_name"],
                "page": results["metadatas"][0][i]["page"],
                "preview": content[:300] + ("..." if len(content) > 300 else ""),
                "full_content": content
            })
        
        return {
            "status": "success",
            "query": query,
            "total_documents_indexed": count,
            "results_returned": len(formatted),
            "results": formatted
        }
    
    except Exception as e:
        return {"status": "error", "message": str(e)}


# ============================================================================
# TOOL 3: Get collection status
# ============================================================================

@mcp.tool()
def get_document_status() -> dict:
    """
    Check how many documents and pages are currently loaded in the search engine.
    
    Returns:
        Statistics about the document collection.
    """
    count = collection.count()
    
    if count == 0:
        return {
            "status": "empty",
            "message": "No documents loaded. Use load_pdf to get started.",
            "document_count": 0
        }
    
    # Get a sample to show which files are loaded
    sample = collection.peek(limit=5)
    
    # Extract unique file names
    files = set()
    for meta in sample["metadatas"]:
        files.add(meta["file_name"])
    
    return {
        "status": "ready",
        "total_pages_indexed": count,
        "files_loaded": list(files),
        "ready_to_search": True
    }


# ============================================================================
# TOOL 4: Clear all documents
# ============================================================================

@mcp.tool()
def clear_documents() -> dict:
    """
    Remove all loaded documents from the search engine.
    
    This clears the ChromaDB collection. You'll need to
    reload PDFs before searching again.
    """
    global collection
    
    count = collection.count()
    
    # Delete and recreate the collection
    chroma_client.delete_collection("pdf_documents")
    collection = chroma_client.get_or_create_collection(name="pdf_documents")
    
    return {
        "status": "success",
        "message": f"Cleared {count} pages from the search engine",
        "documents_remaining": 0
    }


# ============================================================================
# RUN
# ============================================================================
if __name__ == "__main__":
    port = int(os.getenv("PORT", "8004"))
    
    print("=" * 60)
    print("  MCP SERVER: PDF Semantic Search")
    print("=" * 60)
    print()
    print("  Tools available:")
    print("    load_pdf          → Load a PDF file for searching")
    print("    search_documents  → Search loaded PDFs by meaning")
    print("    get_document_status → Check what's loaded")
    print("    clear_documents   → Remove all loaded documents")
    print()
    print("  How it works:")
    print("    1. Load one or more PDFs")
    print("    2. Ask questions about the content")
    print("    3. Get relevant pages back (semantic search)")
    print()
    print(f"  MCP endpoint: http://localhost:{port}/mcp")
    print()
    print("  Try asking the AI:")
    print('    "Load C:/path/to/document.pdf"')
    print('    "What does the document say about security?"')
    print('    "How many pages are indexed?"')
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=port,
            transport="http",
            stateless_http=True
        )
    )
