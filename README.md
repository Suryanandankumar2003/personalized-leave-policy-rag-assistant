# Personalized Leave Policy RAG Assistant

A Personalized Leave Policy Assistant built using **Django + RAG (Retrieval-Augmented Generation)**.

The system provides personalized leave-related answers based on:

* Employee ID
* Employee Grade
* Leave Taken
* Company Leave Policy PDF

The project uses **Mistral AI** for intelligent answer generation and **HuggingFace Embeddings + FAISS** for semantic search.

---

# Features

### Authentication & Personalization

✅ Employee Login using Employee ID

✅ Personalized answers based on:

* Employee Grade
* Leave Taken
* Employee ID

✅ Employee details shown in sidebar

---

### RAG Features

✅ PDF-based Leave Policy Question Answering

✅ Mistral AI for response generation

✅ HuggingFace Embeddings for semantic retrieval

✅ FAISS Vector Database

✅ Modular RAG architecture

---

### UI Features

✅ ChatGPT-like interface

✅ Sidebar Open/Close Button

✅ Full-screen chat mode

✅ Chat History

✅ Clickable Suggested Questions

✅ Enter key to send message

✅ Animated Loader while answer generates

✅ Auto-scroll to latest response

✅ Separate HTML, CSS, and JavaScript files

---

# Tech Stack

### Backend

* Django 5
* Python 3.11

### RAG Stack

* LangChain
* Mistral AI
* HuggingFace Embeddings
* FAISS
* PyPDF

### Data Handling

* Pandas
* OpenPyXL

### Frontend

* HTML
* CSS
* JavaScript

---

# Project Structure

```text
personalized_leave_rag/
│
├── accounts/
│   ├── management/
│   │   └── commands/
│   │       └── import_employees.py
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── rag/
│   ├── loader.py
│   ├── splitter.py
│   ├── embedding.py
│   ├── vectorstore.py
│   ├── prompt.py
│   ├── qa_chain.py
│   └── main_rag.py
│
├── templates/
│   ├── login.html
│   └── chat.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── chat.css
│   │
│   └── js/
│       └── chat.js
│
├── data/
│   ├── leave.pdf
│   └── employees.xlsx
│
├── requirements.txt
├── .env
├── .gitignore
├── runtime.txt
└── manage.py
```

---

# Setup Instructions

## 1. Clone Repository

```powershell
git clone https://github.com/your-username/personalized-leave-policy-rag-assistant.git

cd personalized-leave-policy-rag-assistant
```

---

## 2. Create Virtual Environment

```powershell
python -m venv .venv

.\.venv\Scripts\activate
```

---

## 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## 4. Setup Environment Variables

Create a `.env` file in project root.

Add:

```env
MISTRAL_API_KEY=your_api_key_here
DJANGO_SECRET_KEY=your_secret_key_here
DEBUG=True
```

---

## 5. Database Setup

Run migrations:

```powershell
python manage.py makemigrations

python manage.py migrate
```

---

## 6. Add Employee Excel File

Place employee Excel file inside:

```text
data/employees.xlsx
```

Then import employees:

```powershell
python manage.py import_employees --file data/employees.xlsx
```

---

## 7. Add Leave Policy PDF

Place your leave policy PDF inside:

```text
data/leave.pdf
```

---

## 8. Run Project

```powershell
python manage.py runserver
```

Open browser:

```text
http://127.0.0.1:8000/
```

---

# Login

Login using Employee ID available in Excel.

Example:

```text
Employee ID: E101
```

---

# Example Questions

* How many leaves do I have left?
* Can I take sick leave for 3 days?
* What is Privilege Leave?
* Under what circumstances can LWOP be granted?
* Explain emergency leave procedure.
* Can I apply for 5 days of PL next month?

---

# Screenshots

Add screenshots of:

* Login Page
* Chat Interface
* Personalized Leave Answers
* Sidebar Open/Close

---

# Future Improvements

* Admin Dashboard
* Leave Balance Tracking
* Multi-PDF Support
* Real Authentication
* Speech-to-Text Query
* Dark Mode

---

# Author

**Suryanandan Kumar**

GitHub:
https://github.com/Suryanandankumar2003
