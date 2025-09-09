# Smart Telemedicine & Healthcare System (SIH Project)

## 📌 Overview
This project is developed as part of the **Smart India Hackathon (SIH)**.  
It provides a **telemedicine solution** for rural and underserved areas, enabling patients to access doctors remotely, track medicine availability, and consult specialists without traveling long distances.

The system combines a **web-based frontend** with a **Flask backend** and integrates a **machine learning model** to assist in disease prediction.

---

## 🗂 Project Structure
```
SIH/
├── abc.html
├── appointemnet.html
├── Avalibilty.html
├── DoctorConsult.html
├── index.html
├── QR.html
└── App/
    ├── To run.txt
    ├── backend/
    │   ├── app.py
    │   ├── diseases_dataset_full.csv  (large - see download instructions)
    │   ├── disease_model.pkl
    │   ├── disease_predictor.pkl
    │   ├── Disease_Specialists.csv
    │   ├── Doctors_Contact.csv
    │   └── requirements.txt
    └── frontend/
        ├── index.html
        ├── script.js
        └── style.css
```

---

## ⚙️ Tech Stack
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask)  
- **Machine Learning:** Scikit-learn (disease prediction model)  
- **Database/Files:** CSV datasets for diseases, specialists, and doctor contacts  

---

## 🚀 Installation & Setup
1. Clone this repository:
   ```bash
   git clone <repo-link>
   cd SIH/App/backend
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the backend server:
   ```bash
   python app.py
   ```

5. Open the **frontend**:
   - Navigate to `SIH/App/frontend/index.html`  
   - Or open the main landing page `SIH/index.html` in your browser  

---

## 🎯 Features
- ✅ Remote doctor consultation  
- ✅ Disease prediction using ML  
- ✅ Doctor availability and contact info  
- ✅ Medicine stock tracking  
- ✅ QR integration for easy access  

---

## 📖 How to Use
1. Open the homepage (`index.html`).  
2. Choose **Consult Doctor**, **Check Availability**, or **Disease Prediction**.  
3. Enter symptoms or select doctors as required.  
4. View results (specialist contact, availability, or prediction).  

---

## 📜 License
This project is developed for **educational and hackathon purposes**.  
Feel free to use and modify with attribution.
