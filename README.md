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

## 🚀 Quick Start (No Installation Required)

You can use the application immediately without installing Python or any libraries:
1. Navigate to the `dist/` folder.
2. Download and run **`KlavyeAnalizPro.exe`**.
3. **Note**: You do NOT need Python installed on your system to run the executable.

## 🛠️ Usage Instructions

1. Run the application.
2. Enter a **Job Name** (optional) and hit **START**.
3. Minimize the app and perform your work in any system (Word, Excel, SAP, etc.).
4. Hit **STOP** when you are finished to save the session.
5. Click **DATA ANALYSIS** to automatically generate and open your professional Excel report.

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
