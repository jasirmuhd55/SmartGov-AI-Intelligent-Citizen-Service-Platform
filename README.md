# 🏛️ AI Powered E-Governance Platform

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Groq](https://img.shields.io/badge/Groq_AI-00A3E0?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> An intelligent, AI-driven complaint management system that empowers citizens to register complaints, track their status in real-time, and interact with an AI chatbot for seamless government service assistance.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Author](#-author)
- [License](#-license)

---

## 🌟 Overview

The **AI Powered E-Governance Platform** bridges the gap between citizens and government services by automating complaint management using Machine Learning and Artificial Intelligence. Citizens can submit complaints, receive a unique tracking ID, and get instant responses through an AI-powered chatbot — all through a clean and intuitive web interface.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📝 **Complaint Registration** | Citizens can register complaints with department, category, and description |
| 🔍 **Complaint Tracking** | Real-time tracking of complaint status using a unique Complaint ID |
| 🤖 **AI Chatbot** | Intelligent chatbot powered by Groq AI for citizen assistance |
| 🎯 **Priority Prediction** | ML model automatically predicts complaint priority (High / Medium / Low) |
| 📊 **Dashboard Interface** | Clean and responsive Streamlit web application |
| 🔒 **Unique Complaint IDs** | Auto-generated IDs for every complaint submission |

---

## 📁 Project Structure

```
AI-EGovernance-System/
│
├── app.py                  # Main Streamlit application entry point
├── chatbot.py              # Groq AI chatbot integration
├── complaint_system.py     # Complaint registration & tracking logic
├── predict_priority.py     # Complaint priority prediction module
├── priority_model.py       # ML model training script
│
├── priority_model.pkl      # Trained ML model (Logistic Regression)
├── vectorizer_model.pkl    # Trained TF-IDF Vectorizer
│
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
```

---

## 🛠️ Technologies Used

- **Python 3.8+** — Core programming language
- **Streamlit** — Web application framework
- **Scikit-learn** — Machine Learning library
- **TF-IDF Vectorization** — Text feature extraction
- **Logistic Regression** — Complaint priority classification
- **Groq AI API** — Large Language Model for chatbot
- **Joblib** — Model serialization and loading
- **Pandas** — Data manipulation and analysis

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI-EGovernance-System.git
cd AI-EGovernance-System
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate        # On macOS/Linux
venv\Scripts\activate           # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Your Groq API Key

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🔑 Get your free API key at [https://console.groq.com](https://console.groq.com)

### 5. Train the ML Model (First Time Only)

```bash
python priority_model.py
```

This generates `priority_model.pkl` and `vectorizer_model.pkl`.

---

## 🚀 Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

Then open your browser and navigate to:

```
http://localhost:8501
```

---

## 🔄 How It Works

```
Citizen Submits Complaint
         ↓
TF-IDF Vectorizer processes complaint text
         ↓
Logistic Regression Model predicts priority
         ↓
Complaint stored with unique ID + priority tag
         ↓
Citizen tracks complaint using their ID
         ↓
AI Chatbot available for queries at any time
```

1. **Complaint Registration** — The citizen fills in the complaint form. The text is vectorized using TF-IDF and passed to the ML model.
2. **Priority Prediction** — The Logistic Regression model classifies the complaint as `High`, `Medium`, or `Low` priority.
3. **Tracking** — A unique Complaint ID is generated. Citizens use this ID to check status updates.
4. **AI Chatbot** — The Groq-powered chatbot answers citizen queries about government services in natural language.

---

## 👨‍💻 Author

**Mohammed Jasir**  
*AI Developer*

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yourusername)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/yourprofile)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">Made with ❤️ for better governance and citizen services</p>
