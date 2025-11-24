# 🚀 Deployment Checklist for Render

## Pre-Deployment (Local)

- [x] Files configured
- [ ] `.env` file created with GEMINI_API_KEY
- [ ] Tested locally: `python app.py`
- [ ] All features working (chat, file upload, RAG)
- [ ] Git repository initialized
- [ ] All changes committed

## GitHub Setup

- [ ] GitHub account created
- [ ] Repository pushed to GitHub

## Render Deployment

### Step 1: Create Account
- [ ] Go to https://render.com
- [ ] Sign up with GitHub account
- [ ] Authorize Render to access your GitHub repos

### Step 2: Create Web Service
- [ ] Click "New +" button
- [ ] Select "Web Service"
- [ ] Connect your `genai-practice` repository
- [ ] Set repository to public (for free tier)

### Step 3: Configure Service
- [ ] Name: `gemini-chatbot`
- [ ] Environment: `Python`
- [ ] Region: `Oregon` (free tier)
- [ ] Plan: `Free`
- [ ] Build Command: `pip install -r requirements.txt`
- [ ] Start Command: `gunicorn app:app`

### Step 4: Add Environment Variables
- [ ] Click "Environment" tab
- [ ] Click "Add Secret File" or "Add Environment Variable"
- [ ] Key: `GEMINI_API_KEY`
- [ ] Value: Your actual Gemini API key
- [ ] Click "Add"

### Step 5: Deploy
- [ ] Click "Create Web Service"
- [ ] Wait for deployment (2-5 minutes)
- [ ] Check deployment logs for errors
- [ ] Once deployed, you'll get a URL like: `https://gemini-chatbot-xxxxx.onrender.com`

## Post-Deployment Testing

- [ ] Visit your deployed app URL
- [ ] Test chat functionality
- [ ] Test file upload
- [ ] Test RAG search
- [ ] Test with/without RAG toggle

## Monitoring

- [ ] Check Render dashboard regularly
- [ ] Monitor logs for errors: https://dashboard.render.com
- [ ] App will sleep if inactive (free tier), restart when visited

## Troubleshooting

**If deployment fails:**
1. Check build logs in Render dashboard
2. Look for error messages
3. Common issues:
   - Missing environment variable
   - Invalid API key
   - Dependency version conflicts

**If app is slow:**
- Free tier has limited resources
- Vector database operations may take time
- Consider upgrading to paid plan if needed

**If no response:**
- Free tier apps sleep after 15 minutes of inactivity
- Just visit the URL again to wake it up
- Takes 30 seconds to restart

## Next Steps

1. ✅ Deployment complete!
2. Share your app URL: `https://your-app-name.onrender.com`
3. Invite others to try it out
4. Consider upgrading if you need better performance

---

**Need Help?**
- Render Docs: https://render.com/docs
- Flask Guide: https://flask.palletsprojects.com/
- Gemini API: https://ai.google.dev/
