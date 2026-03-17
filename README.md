# SpendWise - Personal Finance Tracker

**SpendWise** is a lightweight desktop application built with Python and CustomTkinter, designed to help users track their daily expenses with ease. It features a clean, modern interface and a local SQLite database for secure data storage.

## 🚀 Features

* **Expense Management:** Easily add, view, and delete expenses.
* **Subscription Tracking:** Mark specific expenses as recurring subscriptions and filter them with a single click.
* **Keyboard Navigation:** Fast data entry using `Enter` and `Arrow` keys to navigate between fields without touching the mouse.
* **Input Validation:** Real-time validation for amounts and mandatory fields, featuring visual red alerts for errors.
* **Persistent Storage:** Uses SQLite to ensure your data is saved locally on your machine.
* **Modern UI:** Built with CustomTkinter for a sleek, dark-themed user experience.

## 🛠️ Built With

* **Python 3.13**
* **CustomTkinter** (UI Framework)
* **SQLite3** (Database)

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/spendwise.git](https://github.com/your-username/spendwise.git)
    cd spendwise
    ```

2.  **Install dependencies:**
    ```bash
    pip install customtkinter
    ```

3.  **Run the application:**
    ```bash
    python main.py
    ```

## 🖥️ Usage

1.  Enter the **Category**, **Amount**, and **Description** of your expense.
2.  Use the **Subscription Switch** if the expense is recurring.
3.  Press `Enter` to jump between fields or to save your entry.
4.  Use the **"Show SUBS only"** switch at the top to filter your recurring costs.
5.  View your total spending automatically calculated at the bottom.

## 🛣️ Roadmap (v2.0)
* [ ] Advanced data visualization (Charts and Graphs).
* [ ] Custom category icons.
* [ ] Multi-currency support.
* [ ] Export data to CSV/Excel.

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).