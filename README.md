# KeyboardTracker Pro 🚀

A high-end, system-wide typing analytics and productivity tool designed for reporting professionals.

## 💡 Motivation

Many professionals spend their entire day typing reports across multiple systems (Word, Excel, SAP, Browsers, etc.). This tool was created to help users quantify their work, track their typing speed (WPM), and analyze their productivity on a per-job basis. It bridges the gap between raw effort and measurable data.

## ✨ Features

- **Global Key Tracking**: Records every keystroke across any Windows application (Word, Outlook, etc.).
- **Professional Dashboard**: A sleek, modern Dark Mode UI built with CustomTkinter.
- **Job/Report Management**: Tag your sessions (e.g., "Morning Report", "Client Email") to see specific analytics for each task.
- **Interactive Session History**: View your daily tasks in a scrollable, real-time list.
- **Excel Analytics**: Export your daily data into a professional Excel Dashboard featuring KPI cards, charts, and detailed session breakdowns.
- **Privacy First**: All data is stored locally on your machine in a simple CSV format.

## 🛠️ Usage

### For Users
1. Go to the `dist` folder.
2. Run `KlavyeAnalizPro.exe`.
3. Enter a **Job Name** (optional) and hit **START**.
4. Minimize the app and do your work.
5. Hit **STOP** when you are done to save the session.
6. Click **DATA ANALYSIS** to generate your Excel report.

### For Developers
If you want to run the source code:
1. Ensure you have Python installed.
2. Install dependencies:
   ```bash
   pip install customtkinter pynput xlsxwriter
   ```
3. Run the application:
   ```bash
   python app.py
   ```

## 📦 Project Structure

- `app.py`: Main GUI and logic.
- `stats_manager.py`: Data persistence and Excel report engine.
- `dist/`: Contains the portable executable.

## 🚀 Built With
- **Python**
- **CustomTkinter** (UI)
- **Pynput** (Global Listener)
- **XlsxWriter** (Excel Reporting)

---
*Stay productive and keep typing!*
