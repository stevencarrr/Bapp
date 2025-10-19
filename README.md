# BApp – Personal Budgeting Application

**BApp** is a simple personal budgeting application I built in my spare time using Python and Kivy. The app allows users to track income, bills, and general spending in one place, and view summaries of their financial activity.

---

## 💡 About the Project

This project was created as a self-led learning exercise to improve my Python programming skills and learn more about graphical user interface (GUI) development using Kivy.

I also used SQLite to handle data storage for persistent user entries like income and expenses.

---

## 🛠️ Features

- **Track Monthly Income**  
  Input monthly wage or other income and store it in a local database.

- **Log Bills and Expenses**  
  Save regular or one-time bills by amount and category.

- **Track General Spending**  
  Add any extra spending to stay on top of finances.

- **View Totals**  
  See total income, total bills, total spending, and how much money is left after expenses.

- **Data Management**  
  - View tables of previous entries  
  - Delete the most recent entry from any category with confirmation popups

---

## 🖥️ Technologies Used

- **Python**
- **Kivy** (for the user interface)
- **SQLite** (for local data storage)

---

## 📂 Project Structure

- `main.py` – Core application logic and screen definitions
- `.kv file` – User interface design and layout (created using Kivy Language)
- `bapp.db` – SQLite database storing all financial entries (auto-created)

---

## 🚀 How to Run

1. Ensure Python and Kivy are installed  
   (you can install Kivy via pip: `pip install kivy`)
2. Save the Python script and `.kv` file in the same directory.
3. Run the app using:
   ```bash
   python main.py
