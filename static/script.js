// JavaScript for Gemini Chatbot with RAG
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const chatBox = document.getElementById('chatBox');
const ragToggle = document.getElementById('ragToggle');

chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message) return;
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    messageInput.value = '';
    messageInput.focus();
    
    // Show loading indicator
    const loadingId = addLoadingIndicator();
    
    try {
        // Send message to backend with RAG toggle
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                message,
                use_rag: ragToggle.checked 
            })
        });
        
        const data = await response.json();
        
        // Remove loading indicator
        removeLoadingIndicator(loadingId);
        
        if (data.status === 'success') {
            addMessageToChat(data.response, 'bot');
        } else {
            addMessageToChat(`Error: ${data.error}`, 'bot');
        }
    } catch (error) {
        removeLoadingIndicator(loadingId);
        addMessageToChat(`Connection error: ${error.message}`, 'bot');
    }
    
    // Scroll to bottom
    chatBox.scrollTop = chatBox.scrollHeight;
});

function addMessageToChat(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const p = document.createElement('p');
    p.textContent = text;
    
    messageDiv.appendChild(p);
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function addLoadingIndicator() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    messageDiv.id = 'loading-' + Date.now();
    
    const loading = document.createElement('div');
    loading.className = 'loading';
    loading.innerHTML = '<span></span><span></span><span></span>';
    
    messageDiv.appendChild(loading);
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    
    return messageDiv.id;
}

function removeLoadingIndicator(id) {
    const element = document.getElementById(id);
    if (element) {
        element.remove();
    }
}

function toggleSettings() {
    const panel = document.getElementById('settingsPanel');
    if (panel.style.display === 'none') {
        panel.style.display = 'block';
    } else {
        panel.style.display = 'none';
    }
}

async function addDocument() {
    const documentInput = document.getElementById('documentInput');
    const document = documentInput.value.trim();
    
    if (!document) {
        alert('Please enter a document');
        return;
    }
    
    try {
        const response = await fetch('/api/add-document', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ document })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            addMessageToChat('✅ Document added to knowledge base!', 'bot');
            documentInput.value = '';
            document.getElementById('settingsPanel').style.display = 'none';
        } else {
            addMessageToChat(`Error: ${data.error}`, 'bot');
        }
    } catch (error) {
        addMessageToChat(`Error adding document: ${error.message}`, 'bot');
    }
}

async function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('Please select a file');
        return;
    }
    
    // Check file type
    const fileName = file.name.toLowerCase();
    if (!fileName.endsWith('.pdf') && !fileName.endsWith('.docx')) {
        alert('Only PDF and DOCX files are allowed');
        return;
    }
    
    // Check file size (16MB max)
    if (file.size > 16 * 1024 * 1024) {
        alert('File size must be less than 16MB');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    // Show uploading message
    addMessageToChat(`📁 Uploading ${file.name}...`, 'bot');
    
    try {
        const response = await fetch('/api/upload-file', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            addMessageToChat(`✅ ${data.message}`, 'bot');
            fileInput.value = '';
            document.getElementById('settingsPanel').style.display = 'none';
        } else {
            addMessageToChat(`❌ Error: ${data.error}`, 'bot');
        }
    } catch (error) {
        addMessageToChat(`❌ Error uploading file: ${error.message}`, 'bot');
    }
}
