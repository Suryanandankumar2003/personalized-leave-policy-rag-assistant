# Personalized Leave RAG

A Personalized Leave Policy Assistant built using **Django + RAG (Retrieval-Augmented Generation)**.

The system provides personalized leave-related answers based on:

* Employee ID
* Grade
* Leave Taken
* Company Leave Policy PDF

The project uses **Mistral AI** for answer generation and **HuggingFace Embeddings + FAISS** for semantic search.

---

# Features

✅ Employee login using Employee ID

✅ Employee data imported from Excel

✅ Personalized answers based on employee profile

✅ Leave Policy PDF question answering

✅ Chat history support

✅ Suggested clickable questions

✅ Sidebar open/close functionality

✅ Loader animation while generating answer

✅ ChatGPT-like UI

✅ Modular RAG architecture

---

# Tech Stack

### Backend

* Django 5
* Python 3.11

### RAG Components

* LangChain
* Mistral AI
* HuggingFace Embeddings
* FAISS Vector Database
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
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── rag/
│   ├── loader.py
│   ├── splitter.py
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
│   └── css/
│       ├── style.css
│       └── chat.css
│
├── data/
│   ├── leave.pdf
│   └── employees.xlsx
│
├── requirements.txt
├── .env
├── .gitignore
└── manage.py
```

---

# Setup Instructions

## 1. Clone Repository

```powershell
git clone https://github.com/Suryanandankumar2003/personalized-leave-policy-rag-assistant.git
cd personalized_leave_rag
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

Create a `.env` file in the project root.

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

## 6. Import Employee Data from Excel

Place employee Excel file inside:

```text
data/employees.xlsx
```

Then run:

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

Login using **Employee ID** available in the Excel file.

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
* Explain emergency leave process.

---

# Future Improvements

* Admin Dashboard
* Employee Leave Balance Tracking
* Real Database Integration
* Multi-PDF Support
* Better Authentication
* Speech-to-Text Queries

---

# Author

**Suryanandan Kumar**
