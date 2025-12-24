# 🧠 Personal AI Assistant (FastAPI + GitHub + Gmail + OpenAI)

A full-fledged **Personal AI Assistant backend** built using **FastAPI** that integrates **GitHub**, **Gmail (OAuth 2.0)**, and **OpenAI** to track productivity, communication workload, and generate AI-powered daily insights.

This project demonstrates **real-world backend engineering**, secure authentication, API integrations, and AI orchestration.

---

## 🚀 Features

### 🔹 GitHub Integration

* Fetches recent **public GitHub activity**
* Processes raw events into:

  * Commit count
  * Pull request count
  * Issue activity
* Endpoints:

  * `/github/activity/{username}`
  * `/github/summary/{username}`
  * `/github/daily-report/{username}`
  * `/github/ai-summary/{username}`

---

### 🔹 Gmail Integration (OAuth 2.0)

* Secure Google OAuth 2.0 authentication
* Reads **email metadata only** (privacy-safe)
* Fetches:

  * Unread email count
  * Important email count
* Endpoint:

  * `/gmail/summary`

---

### 🔹 AI-Powered Insights

* Uses OpenAI to generate **natural-language productivity insights**
* Runtime-safe AI client initialization
* Graceful fallback when API quota is exceeded or key is missing

---

### 🔹 Combined Personal Assistant Insight

* Merges GitHub productivity + Gmail workload
* Generates a **single daily assistant-style insight**
* Endpoint:

  * `/assistant/daily-insight/{username}`

---

## 🏗 Project Architecture

```text
backend/
├── app/
│   ├── main.py
│   ├── routes/
│   │   ├── github_routes.py
│   │   ├── gmail_routes.py
│   │   └── assistant_routes.py
│   ├── services/
│   │   ├── github_service.py
│   │   ├── github_summary.py
│   │   ├── github_report.py
│   │   ├── gmail_service.py
│   │   ├── ai_service.py
│   │   └── assistant_service.py
│   ├── credentials.json   # Gmail OAuth 
│   └── token.pickle       # Gmail OAuth token 
```

---

## 🧰 Tech Stack

* **Backend Framework:** FastAPI
* **Language:** Python 3.10+
* **APIs Used:**

  * GitHub REST API
  * Gmail API (OAuth 2.0)
  * OpenAI API
* **Authentication:**

  * Environment variables (GitHub & OpenAI)
  * OAuth 2.0 (Gmail)
* **AI:** OpenAI (GPT-based insights)

---

## 🔐 Environment Variables

```bash
GITHUB_TOKEN=ghp_your_github_token
OPENAI_API_KEY=sk_your_openai_api_key
```

Gmail integration requires `credentials.json` generated from Google Cloud Console.

### Make environment variables permanent on Windows

```powershell
setx GITHUB_TOKEN "ghp_your_github_token"
setx OPENAI_API_KEY "sk_your_openai_api_key"
```

Restart the terminal after setting them.

---

## ▶️ Running the Project

### 1️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the server

```bash
python -m uvicorn backend.app.main:app
```

### 4️⃣ Open Swagger UI

```text
http://127.0.0.1:8000/docs
```

---

## 📊 Sample Output

```json
{
  "username": "Abhiram2031",
  "ai_summary": "You were productive on GitHub today with multiple commits. However, you have several unread emails. Consider clearing inbox tasks before starting deep coding tomorrow."
}
```

---

## 🧠 Key Engineering Highlights

* Modular service-based architecture
* Secure OAuth 2.0 implementation
* Runtime-safe OpenAI client initialization
* Graceful handling of external API failures
* Production-style environment variable management
* Debugged real-world issues with Windows, Uvicorn, and OAuth

---

## 🚧 Future Enhancements

* Calendar integration
* Daily productivity history storage
* Frontend dashboard
* Notification system
* Cloud deployment (Render / Railway / AWS)