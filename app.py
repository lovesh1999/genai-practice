"""Flask web app for Gemini chatbot with RAG capabilities."""
from flask import Flask, render_template, request, jsonify
from google import genai
from config import MODEL_NAME
from vector_db import add_documents, search_documents, get_collection_stats, get_all_documents
from file_parser import extract_text_from_file, split_text_into_chunks
import os
from dotenv import load_dotenv
from werkzeug.utils import secure_filename

load_dotenv()

# Configure file upload
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'docx'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize Gemini client
client = genai.Client()


def allowed_file(filename):
    """Check if file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# Initialize vector DB with knowledge base on startup
def initialize_knowledge_base():
    """Initialize vector DB with default knowledge base."""
    try:
        # Check if we already have documents
        if get_collection_stats() > 0:
            return
    except:
        pass
    
    # Add default knowledge base
    knowledge_base = [
        "Python is a high-level, interpreted programming language known for simplicity and readability.",
        "Machine learning is a subset of artificial intelligence that enables systems to learn from data.",
        "Vector databases store high-dimensional embeddings and support semantic search.",
        "Chroma is an open-source vector database designed for AI applications.",
        "RAG (Retrieval-Augmented Generation) combines retrieval and generation for better AI responses.",
        "Gemini is Google's AI model for multimodal understanding and generation.",
        "Natural language processing helps computers understand and process human language.",
        "Embeddings are numerical representations of text that capture semantic meaning.",
        "Lovesh means to care, cherish, and have a deep affection for someone or something."
    ]
    
    ids = [f"kb_{i}" for i in range(len(knowledge_base))]
    try:
        add_documents(knowledge_base, ids)
    except:
        pass

# Initialize on startup
initialize_knowledge_base()


@app.route("/")
def home():
    """Render the chat interface."""
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle chat requests with RAG."""
    try:
        data = request.json
        user_message = data.get("message", "").strip()
        use_rag = data.get("use_rag", True)
        
        if not user_message:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        # Use RAG if enabled
        if use_rag:
            try:
                # Search for relevant documents
                search_results = search_documents(user_message, n_results=3)
                
                # Build context from retrieved documents
                context = "Here are relevant documents from the knowledge base:\n\n"
                for i, doc in enumerate(search_results['documents'][0], 1):
                    context += f"{i}. {doc}\n"
                
                # Create augmented prompt
                augmented_prompt = f"""{context}

Based on the above documents, answer this question: {user_message}"""
                
                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=augmented_prompt
                )
            except Exception as e:
                # Fallback to direct response if RAG fails
                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=user_message
                )
        else:
            # Direct response without RAG
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=user_message
            )
        
        return jsonify({
            "response": response.text,
            "status": "success"
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "error"
        }), 500


@app.route("/api/add-document", methods=["POST"])
def add_document():
    """Add a document to the knowledge base."""
    try:
        data = request.json
        document = data.get("document", "").strip()
        
        if not document:
            return jsonify({"error": "Document cannot be empty"}), 400
        
        # Generate a unique ID
        doc_id = f"user_doc_{len(get_all_documents()['ids'])}"
        add_documents([document], [doc_id])
        
        return jsonify({
            "status": "success",
            "message": "Document added to knowledge base"
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "error"
        }), 500


@app.route("/api/upload-file", methods=["POST"])
def upload_file():
    """Handle file upload (PDF or DOCX)."""
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if not allowed_file(file.filename):
            return jsonify({"error": "Only PDF and DOCX files are allowed"}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from file
        text = extract_text_from_file(filepath)
        
        if not text:
            return jsonify({"error": "Could not extract text from file"}), 400
        
        # Split text into chunks
        chunks = split_text_into_chunks(text, chunk_size=500)
        
        # Add chunks to vector DB
        doc_ids = [f"file_{filename}_{i}" for i in range(len(chunks))]
        metadatas = [{"source": f"file: {filename}", "chunk": i} for i in range(len(chunks))]
        
        add_documents(chunks, doc_ids, metadatas)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            "status": "success",
            "message": f"File uploaded successfully! {len(chunks)} chunks added to knowledge base"
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "error"
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
