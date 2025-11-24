# 🤖 Gemini Chatbot with RAG

A full-featured AI chatbot powered by Google's Gemini API with Retrieval-Augmented Generation (RAG) using Chroma vector database.

## ✨ Features

- 💬 **Chat with Gemini** - Ask questions and get AI responses
- 🔍 **Vector Search (RAG)** - Search through your knowledge base
- 📄 **File Upload** - Upload PDF and DOCX files to add to knowledge base
- 📚 **Custom Documents** - Add text documents as context
- 🎨 **Beautiful UI** - Modern, responsive web interface
- 🗂️ **Persistent Storage** - All data saved locally in Chroma

## 🚀 Quick Start (Local)

### Prerequisites
- Python 3.8+
- Gemini API Key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd genai-practice
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

5. **Run the app:**
   ```bash
   python app.py
   ```

6. **Open in browser:**
   ```
   http://localhost:5000
   ```

## 🌐 Deploy to Render (Free)

### Steps:

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

2. **Create Render Account:**
   - Go to https://render.com
   - Sign up with GitHub

3. **Create New Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Name: `gemini-chatbot`
   - Region: `Oregon`
   - Plan: `Free`

4. **Build & Start Commands:**
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn app:app`

5. **Environment Variables:**
   - Click "Environment"
   - Add variable: `GEMINI_API_KEY` = your_api_key_here

6. **Deploy:**
   - Click "Create Web Service"
   - Wait for deployment (2-5 minutes)
   - Your app will be live at `https://your-app-name.onrender.com`

## 📁 Project Structure

```
genai-practice/
├── app.py                      # Flask application
├── config.py                   # Configuration
├── vector_db.py               # Vector database management
├── file_parser.py             # PDF/DOCX file parsing
├── requirements.txt           # Python dependencies
├── Procfile                   # Render deployment config
├── render.yaml               # Render configuration
├── .env.example              # Environment variables template
├── templates/
│   └── index.html           # Web UI
├── static/
│   ├── style.css            # Styling
│   └── script.js            # Frontend logic
└── chroma_data/             # Vector database (local)
```

## 🎯 How to Use

### Chat with RAG
1. Type your question in the chat
2. The system searches your knowledge base for relevant documents
3. Gemini generates a response based on the context

### Add Documents
1. Click ⚙️ (settings)
2. Type or paste text → Click "Add Document"
3. Or upload PDF/DOCX file → Click "Upload File"

### Toggle RAG
- Check/uncheck "Enable RAG (Vector Search)" in settings
- When disabled, Gemini answers directly without searching

## 📋 Requirements

See `requirements.txt` for full list:
- google-genai
- python-dotenv
- flask
- chromadb
- python-docx
- PyPDF2
- gunicorn

## 🔑 API Keys

Get your free Gemini API key:
1. Visit https://aistudio.google.com/app/apikey
2. Click "Get API Key"
3. Copy and paste in your `.env` file

## 🐛 Troubleshooting

**"ModuleNotFoundError"**
```bash
pip install -r requirements.txt
```

**"API key not valid"**
- Get a fresh API key from Google AI Studio
- Make sure it's in your `.env` file as `GEMINI_API_KEY`

**"File upload not working"**
- Check file size (max 16MB)
- Ensure it's PDF or DOCX format

## 📝 Environment Variables

```
GEMINI_API_KEY=your_api_key_here
FLASK_ENV=production
DEBUG=False
```

## 🚀 Advanced Deployment

### Deploy on Other Platforms

**Railway:**
```bash
railway link
railway up
```

**Fly.io:**
```bash
flyctl launch
flyctl deploy
```

**Google Cloud Run:**
```bash
gcloud run deploy gemini-chatbot --source .
```

## 📚 Documentation

- [Gemini API Docs](https://ai.google.dev/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Chroma Documentation](https://docs.trychroma.com/)

## 📄 License

MIT License - feel free to use this project!

## 👨‍💻 Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

---

**Built with ❤️ using Gemini API and Chroma Vector Database**
