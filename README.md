# 🤖 Production-Aligned Support Query Classifier (Python + Rule Logic + GenAI Fallback)

### 🚀 Overview
The **Support Query Classifier** is a production-grade system designed to **automatically classify support tickets or customer queries** into predefined categories using a **hybrid approach**:

1. 🧠 **Python Rule-Based Logic** — for fast, low-cost classification using keyword and regex rules.
2. ⚡ **GenAI Fallback (Azure OpenAI GPT‑4o‑mini)** — for intelligent classification when rules are uncertain.

It’s optimized for real-world production environments where **speed**, **accuracy**, and **cost-efficiency** all matter.

---

## 🏗️ Project Architecture

```plaintext
User Query
   ↓
Text Preprocessing (normalize text, remove noise)
   ↓
Rule-Based Classifier (regex & keyword matching)
   ↓
Confidence < threshold? → Yes → GenAI (Azure GPT‑4o‑mini)
   ↓
Final Category → JSON Output
```

---

## 🧩 Folder Structure

```bash
support_query_classifier/
├── main.py                        # Entry point (CLI-based)
├── classifier/
│   ├── rule_based.py              # Rule engine using regex & keywords
│   ├── genai_fallback.py          # Azure OpenAI integration
│   ├── utils.py                   # Helper functions
├── ui/
│   └── app.py                     # Streamlit Web UI
├── data/
│   ├── sample_queries.csv         # Sample input for testing
├── .env.example                   # Example environment variables
├── requirements.txt               # Dependencies list
└── README.md                      # Project documentation
```

---

## ⚙️ Setup Guide (Windows)

### 1️⃣ Clone or Download the Project
Download the pre-built ZIP and extract it:  
👉 [support_query_classifier.zip](sandbox:/mnt/data/support_query_classifier.zip)

### 2️⃣ Create & Activate Virtual Environment
```bat
cd support_query_classifier
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies
```bat
pip install -r requirements.txt
```

### 4️⃣ Setup Environment Variables
Copy `.env.example` to `.env` and fill your Azure details:
```ini
AZURE_OPENAI_API_KEY=your_key
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_API_VERSION=2025-01-01-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
AZURE_OPENAI_MODEL_NAME=gpt-4o-mini
CLASSIFIER_THRESHOLD=0.6
```

---

## 🧪 Usage (CLI Mode)

### Classify a Single Query
```bash
python main.py -q "I was charged twice for my subscription"
```

### Classify Multiple Queries (CSV File)
```bash
python main.py -i data\sample_queries.csv -o data\output.csv
```

### Output Example
| query | label | source | rule_confidence | explanation |
|-------|--------|---------|----------------|--------------|
| I was charged twice for my subscription | billing | rules | 1.00 | Rules matched strongly (keywords: charged, invoice) |
| The app keeps crashing when I open it | technical_issue | rules | 0.98 | High rule match on 'crash' |
| Can you merge two workspaces? | other | genai | 0.32 | GenAI fallback: unclear intent |

---

## 🌐 Web Interface (Streamlit UI)

You can also run this project as a **visual web app** using Streamlit!

### Run Streamlit
```bash
streamlit run ui/app.py
```

Then open your browser to:  
👉 [http://localhost:8501](http://localhost:8501)

### Features
- 📝 Enter or paste a query into a text box  
- 🧩 Get classification instantly (rules + fallback)
- 📊 Shows category, source, confidence & explanation
- 🔍 Expand “Rule Scores” to see how each category scored

---

## 🧠 Supported Categories

| Category | Description | Example Queries |
|-----------|--------------|----------------|
| 💳 **Billing** | Invoices, refunds, payments | “I was charged twice for my invoice” |
| 🧑‍💻 **Technical Issue** | Errors, crashes, slow performance | “App freezes on startup” |
| 🔐 **Login Issue** | Passwords, OTPs, authentication | “Can’t reset my password” |
| ⚙️ **Account Management** | Update, delete, or modify accounts | “Please delete my account” |
| 📘 **Product Information** | How-to, docs, integrations | “How do I connect to the API?” |
| 💡 **Feedback** | Suggestions or complaints | “Add dark mode please!” |
| 🤔 **Other** | General or unrecognized queries | “Tell me about enterprise pricing” |

---

## 🧩 Example Queries to Try

### Billing
- “I was overcharged this month.”  
- “Please send my GST invoice.”  
- “I need a refund for last month’s payment.”  

### Technical Issue
- “The dashboard isn’t loading any data.”  
- “I’m getting a 504 Gateway Timeout.”  
- “Your mobile app keeps crashing.”  

### Login Issue
- “I forgot my password.”  
- “OTP not received for login.”  
- “Account locked after multiple attempts.”  

### Account Management
- “Please delete my account.”  
- “Change my registered email address.”  
- “I want to upgrade my subscription.”  

### Product Information
- “How do I integrate this with Slack?”  
- “Do you have an API for external access?”  
- “Is there a tutorial for beginners?”  

### Feedback
- “Love the app, but it’s slow sometimes.”  
- “Can you add night mode?”  
- “Feature request: export reports to CSV.”  

### GenAI Fallback (Ambiguous)
- “Can you merge two workspaces into one organization?”  
- “Do you offer student discounts?”  
- “What’s your data retention policy?”  

---

## 🧮 How It Works

| Step | Action | Description |
|------|---------|-------------|
| 1️⃣ | **Normalize Query** | Converts to lowercase, removes noise |
| 2️⃣ | **Keyword & Regex Matching** | Each category has predefined rules |
| 3️⃣ | **Score Calculation** | Weighted sum → Confidence value |
| 4️⃣ | **Fallback Trigger** | If confidence < threshold → GenAI |
| 5️⃣ | **Azure OpenAI Classification** | GPT‑4o‑mini produces JSON output |
| 6️⃣ | **Result Merging** | Returns unified label & explanation |

---

## 🧰 Technologies Used

| Component | Technology |
|------------|-------------|
| **Programming Language** | Python 3.11+ |
| **LLM Provider** | Azure OpenAI GPT‑4o‑mini |
| **Frontend UI** | Streamlit |
| **Environment Management** | python-dotenv |
| **Data Handling** | pandas |
| **Rule Logic** | Regex + keyword matching |

---

## 🧠 Design Highlights

- 🧩 **Modular architecture:** easily extend rules or add APIs.  
- ⚡ **Cost-optimized:** most queries handled by rules; GenAI used sparingly.  
- 🧱 **Production-aligned:** deterministic, configurable thresholds.  
- 🧭 **Explainable AI:** each classification includes reasoning trace.  

---

## 💬 Future Enhancements

- Add **FastAPI endpoint** for integration with ticketing systems.  
- Introduce **feedback learning** to auto-tune thresholds.  
- Expand **multilingual support** (e.g., Hindi, Spanish).  
- Visualize **confidence distribution** using Streamlit charts.  

---

## 🧑‍💻 Author
**Arinjay Jha**  

---

## 📦 Download the Full Project

You can download the complete working project (rules + GenAI + Streamlit UI) here:  
👉 [Download support_query_classifier.zip](sandbox:/mnt/data/support_query_classifier.zip)

---

## 🏁 License
This project is open-source for educational and demonstration purposes.  
Feel free to reuse or adapt it with attribution.

---

### 🌟 Show it off!
Use this in your **resume or portfolio** to demonstrate:
> “I built a hybrid AI system that uses deterministic rule logic with a GenAI fallback — a real-world production design pattern used in modern AI systems.”
