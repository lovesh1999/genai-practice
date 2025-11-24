# 🚀 Deploy to Render - Quick Steps

## You're Ready! Here's What to Do:

### Step 1: Go to Render
- Visit: https://render.com
- Sign up with your GitHub account (lovesh1999)
- Authorize Render to access your GitHub repos

### Step 2: Create Web Service
1. Click "New +" button (top right)
2. Select "Web Service"
3. Find and select your `genai-practice` repository
4. Click "Connect"

### Step 3: Configure Deployment
Fill in these settings:

| Setting | Value |
|---------|-------|
| **Name** | `gemini-chatbot` |
| **Environment** | `Python` |
| **Region** | `Oregon` |
| **Plan** | `Free` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |

### Step 4: Add Environment Variables
1. Scroll down to "Environment"
2. Click "Add Environment Variable"
3. Enter:
   - **Key:** `GEMINI_API_KEY`
   - **Value:** Your actual Gemini API key (from Google AI Studio)
4. Click "Save"

### Step 5: Deploy!
Click the "Create Web Service" button at the bottom

### ⏳ Wait for Deployment
- Render will start building (2-5 minutes)
- Check the logs for any errors
- Once done, you'll get a URL like:
  ```
  https://gemini-chatbot-xxxxx.onrender.com
  ```

## 🎯 That's It!

Your app will be live and accessible globally!

---

## ℹ️ Your Repository Details:
- **GitHub URL:** https://github.com/lovesh1999/genai-practice
- **Branch:** master
- **Ready for:** Render, Railway, Fly.io, or any other platform

## 🎨 Features Live on Deployment:
✅ Chat with Gemini  
✅ Vector Search (RAG)  
✅ PDF/DOCX Upload  
✅ Custom Documents  
✅ Beautiful UI  

---

**Need Help?**
- Render Dashboard: https://dashboard.render.com
- Check deployment logs if something goes wrong
- Contact Render support: https://support.render.com

Good luck! 🚀
