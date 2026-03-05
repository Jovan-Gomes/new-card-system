# Petrol Pump Prepaid Card System ⛽💳

A modern, high-performance desktop application built with **Python (PyQt6)** and **Supabase** to manage customer prepaid fuel cards. This system features a real-time analytics dashboard, secure authentication, and a responsive "Emerald & Forest" design system.

---

## 🚀 Features

- **Real-time Dashboard:** Visual analytics using `pyqtgraph` for transaction trends and system summaries.
- **Customer Management:** Onboard new customers, issue prepaid cards, and manage card statuses (Active/Inactive).
- **Secure Transactions:** Fast and reliable balance recharging and purchase logging.
- **Responsive UI:** Fully asynchronous database operations using a custom `Worker` threading system to ensure the UI never freezes.
- **Robust Backend:** Powered by Supabase (PostgreSQL) for secure data storage and authentication.
- **Custom Styling:** Beautiful "Emerald & Forest" theme implemented via custom QSS and the Inter font family.

---

## 🛠️ Tech Stack

- **Frontend:** [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) (GUI Framework)
- **Backend-as-a-Service:** [Supabase](https://supabase.com/) (Auth + Database)
- **Analytics:** [pyqtgraph](https://www.pyqtgraph.org/) & `numpy`
- **Configuration:** `python-dotenv`
- **Packaging:** `PyInstaller`

---

## 📂 Project Structure

```text
├── core/               # Business logic, Supabase client, & utilities
├── ui/                 # PyQt6 widgets, pages, and QSS styling
│   └── pages/          # Individual app modules (Dashboard, Recharge, etc.)
├── assets/             # Static assets (logos, icons)
├── fonts/              # Custom Inter font family
├── tests/              # Automated test suite
└── main.py             # Application entry point
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/new-card-system.git
cd new-card-system
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root directory and add your Supabase credentials:
```env
SUPABASE_URL=your_project_url
SUPABASE_ANON_KEY=your_anon_public_key
```

### 4. Run the Application
```bash
python main.py
```

---

