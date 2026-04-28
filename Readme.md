# 🚀 Multimodal Image Explanation API

A production-ready FastAPI application that uses a multimodal Large Language Model (LLM) to analyze images and generate meaningful explanations.

---

## 🔍 Overview

This project allows users to upload an image and receive an AI-generated explanation using a vision-language model.

It demonstrates:

* Multimodal AI integration (image + text)
* FastAPI backend development
* Secure API design with Bearer Token authentication
* Input validation and error handling

---

## ⚙️ Tech Stack

* **FastAPI** – Backend framework
* **LangChain** – LLM orchestration
* **OpenRouter API** – Access to multimodal models
* **Python** – Core language

---

## ✨ Features

* 📸 Upload an image and get AI-generated explanation
* 🔐 Bearer Token authentication for secure access
* ⚡ Fast and lightweight API
* 🛡️ Input validation (file type, size, empty file)
* 🌐 Ready for deployment

---

## 📡 API Endpoints

### `GET /`

Returns a welcome message.

---

### `POST /explain_image`

#### 🔐 Headers:

```
Authorization: Bearer YOUR_API_TOKEN
```

#### 📥 Request:

* Content-Type: `multipart/form-data`
* Body:

  * `file` → image file (JPG/PNG)

#### 📤 Response:

```json
{
  "status": "success",
  "filename": "example.jpg",
  "explanation": "This image shows..."
}
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create a `.env` file:

```env
OPEN_ROUTER_API_KEY=your_openrouter_api_key
API_TOKEN=your_secret_token
```

---

### 5️⃣ Run the server

```bash
uvicorn main:app --reload
```

---

### 6️⃣ Test the API

Open in browser:

```
http://127.0.0.1:8000/docs
```

Use Swagger UI to upload an image and test.

---

## 🔐 Authentication

This API uses simple Bearer Token authentication.

Include this header in every request:

```
Authorization: Bearer YOUR_API_TOKEN
```

---

## ⚠️ Error Handling

The API handles:

* Missing file
* Empty uploads
* Invalid file types
* Large files
* Authentication errors
* LLM failures

---

## 💡 Example Use Cases

* 📊 Chart and graph explanation
* 🧾 Document understanding
* 🖼️ General image description
* 🤖 AI-powered automation pipelines

---

## 🚀 Future Improvements

* JWT-based authentication
* Image preprocessing & optimization
* Support for structured JSON outputs
* Integration with RAG pipelines
* Frontend UI for uploads

---

## 👨‍💻 Author

**Aashish Kumar Saini**

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
