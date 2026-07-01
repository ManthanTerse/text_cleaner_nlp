# 🧹 NLP Text Cleaner

A lightweight **Flask-based NLP web application** that cleans and preprocesses raw text using **NLTK**. The application performs essential text preprocessing tasks commonly used in Natural Language Processing (NLP) pipelines, making text ready for machine learning and deep learning models.

---

## 🚀 Features

* Remove punctuation
* Convert text to lowercase
* Tokenization
* Stopword removal
* Stemming
* Lemmatization
* Remove extra whitespaces
* User-friendly Flask web interface
* Instant text preprocessing results

---

## 🛠️ Tech Stack

### Backend

* Python
* Flask
* NLTK

### Frontend

* HTML
* CSS
* Bootstrap
* Jinja2

---

## 📂 Project Structure

```
nlp_text_cleaner/
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ManthanTerse/text_cleaner_nlp.git
cd text_cleaner
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download NLTK resources

```python
import nltk

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📋 Example

### Input

```
Hello!! This is an Example sentence, created for NLP preprocessing.
```

### Output

```
hello exampl sentenc creat nlp preprocess
```

*(Output may vary depending on the preprocessing steps enabled.)*

### Demo
<img width="962" height="851" alt="image" src="https://github.com/user-attachments/assets/64464116-8621-45e7-a41c-90f54f49781f" />

---

## 📚 NLP Techniques Used

* Text Normalization
* Tokenization
* Stopword Removal
* Stemming
* Lemmatization
* Text Cleaning

---

## 💡 Use Cases

* Sentiment Analysis
* Spam Detection
* Text Classification
* Chatbots
* Document Processing
* Machine Learning Data Preprocessing
* Deep Learning NLP Pipelines

---

## 📦 Requirements

* Python 3.10+
* Flask
* NLTK

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🔮 Future Improvements

* Text summarization
* Named Entity Recognition (NER)
* Part-of-Speech (POS) tagging
* Language detection
* Keyword extraction
* Text similarity analysis
* File (.txt/.pdf/.docx) upload support
* REST API endpoints
* Docker deployment

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

## 👨‍💻 Author

**Manthan Terse**

If you found this project useful, consider giving it a ⭐ on GitHub!
