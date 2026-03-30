# 🛡 Scam Message Detector

A hybrid scam detection web application that analyzes SMS, emails, and messages to identify potential phishing or fraudulent content using **Machine Learning + Rule-Based techniques**.

---

## 🚀 Live Demo
🔗 https://scammessageclassifier.vercel.app/

---

## 📸 UI Preview

<img src="https://github.com/user-attachments/assets/918ac374-6409-4a96-866f-cb212bfbaf40" width="400"/>

---

## 🧠 Features

- ✅ Detects scam vs safe messages
- ⚡ Fast rule-based detection for obvious scams
- 🤖 ML-based classification using TF-IDF + Naive Bayes
- 📊 Confidence score for predictions
- ⚠️ Highlights suspicious keywords (red flags)
- 🎨 Clean and modern UI

---

## 🏗 Tech Stack

- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Flask (Python)  
- **Machine Learning:** Scikit-learn (TF-IDF + Multinomial Naive Bayes)  
- **Deployment:** Vercel  

---

## ⚙️ How It Works

1. User inputs a message  
2. Rule-based system checks for strong scam indicators  
3. If unclear → ML model predicts  
4. Output includes:
   - Verdict (SCAM / SAFE)
   - Confidence score
   - Explanation
   - Red flags  

---

## 📂 Project Structure

```
Scam-Detector/
│
├── app.py
├── requirements.txt
├── vercel.json
│
├── api/
│   └── index.py
│
├── model/
│   ├── spam.csv
│   ├── train.py
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── templates/
│   └── index.html
```

---

## 🛠 Installation & Setup

### 1️⃣ Clone the repository
```
git clone https://github.com/your-username/scam-message-classifier.git
cd scam-message-classifier
```

### 2️⃣ Install dependencies
```
pip install -r requirements.txt
```

### 3️⃣ Train the model
```
python model/train.py
```

### 4️⃣ Run the app
```
python app.py
```

Open:
```
http://127.0.0.1:5000
```

---

## 🧪 Example

**Input:**
```
Your bank account has been suspended. Verify immediately at xyz-login.xyz
```

**Output:**
- 🚨 SCAM  
- Confidence: High  
- Red Flags: urgency, suspicious link  

---

## 🎯 Future Improvements

- 🔥 Highlight scam words in text  
- 📱 WhatsApp-style UI  
- 🌐 Chrome Extension  
- 🧠 Deep Learning model  

---

## 👩‍💻 Author

**Yashika Garg**

---

## ⭐ If you like this project
Give it a ⭐ on GitHub!
