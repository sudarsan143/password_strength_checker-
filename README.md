# Password Strength Checker 🔐
*A Python desktop application developed as part of my cybersecurity internship project.*

## 📋 Overview
This tool helps users **evaluate and improve password security**.  
It estimates password entropy, highlights weaknesses, and suggests strong alternatives—all through a clean, modern Tkinter interface.

## ✨ Features
- **Entropy-based Scoring**: Calculates estimated bits of entropy and crack-time projections.
- **Pattern Detection**: Flags dictionary words, keyboard sequences, and common passwords.
- **Password & Passphrase Generator**: Creates secure, random credentials using Python’s `secrets` module.
- **Real-time Strength Meter**: Animated meter updates as you type.
- **Export Options**: Save analysis results as PDF or PNG reports.
- **Theme Support**: Light, Dark, and Neon themes for an attractive UI.

## 🛠️ Tech Stack
- **Language**: Python 3.8+
- **GUI Framework**: Tkinter
- **Other Libraries**: `secrets`, `re`, `reportlab` (for PDF export), `Pillow` (for image export)

## 🚀 Installation & Usage
1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/password-strength-checker.git
   cd password-strength-checker
   ```
2. **Create and activate a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application**
   ```bash
   python password_strength_checker.py
   ```

## 🧩 Project Structure
```
password-strength-checker/
│
├─ password_strength_checker.py   # Main application
├─ requirements.txt               # Python dependencies
└─ README.md                      # This file
```

## 🔒 Security Considerations
- Generated passwords are not stored or logged.
- Clipboard operations (if added) should be cleared after use.
- Exported reports **should never contain actual passwords**—only strength analysis.

## 🧭 Learning Outcomes
This internship project strengthened my skills in:
- **Secure coding practices**
- **User-focused security design**
- GUI development and Python packaging

## 🤝 Contributing
Contributions and suggestions are welcome!  
Please open an issue or submit a pull request.

## 📜 License
MIT License – see [LICENSE](LICENSE) for details.

---
*Developed during my cybersecurity internship to promote better password hygiene and security awareness.*
