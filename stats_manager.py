import csv
import os
from datetime import datetime
import xlsxwriter

class StatsManager:
    def __init__(self, filename="typing_history.csv"):
        self.filename = filename
        self.current_keystrokes = 0
        self.start_time = None
        self.is_running = False
        self.current_job_name = "Genel"
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        new_header = ["Tarih", "İş Adı", "Başlangıç", "Bitiş", "Süre (Saniye)", "Tuş Vuruşu", "Tahmini WPM"]
        if not os.path.exists(self.filename):
            with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(new_header)
        else:
            # Sütun kontrolü ve migrasyon
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.reader(f)
                try:
                    header = next(reader)
                except StopIteration:
                    header = []
            
            if "İş Adı" not in header:
                # Eski dosyayı yedekle ve güncelle
                rows = []
                with open(self.filename, mode='r', encoding='utf-8') as f:
                    reader = csv.reader(f)
                    next(reader) # eski başlığı atla
                    for row in reader:
                        # Eski format: Tarih, Başlangıç, Bitiş, Süre, Tuş, WPM (6 sütun)
                        # Yeni format: Tarih, İş Adı, Başlangıç, Bitiş, Süre, Tuş, WPM (7 sütun)
                        if len(row) == 6:
                            new_row = [row[0], "Genel", row[1], row[2], row[3], row[4], row[5]]
                            rows.append(new_row)
                        else:
                            rows.append(row)
                
                with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(new_header)
                    writer.writerows(rows)

    def start_session(self, job_name="Genel"):
        self.current_keystrokes = 0
        self.start_time = datetime.now()
        self.current_job_name = job_name if job_name.strip() else "Genel"
        self.is_running = True

    def stop_session(self):
        if not self.is_running:
            return None
        
        end_time = datetime.now()
        duration = (end_time - self.start_time).total_seconds()
        wpm = self.calculate_wpm(self.current_keystrokes, duration)
        
        session_data = {
            "date": end_time.strftime("%Y-%m-%d"),
            "job_name": self.current_job_name,
            "start": self.start_time.strftime("%H:%M:%S"),
            "end": end_time.strftime("%H:%M:%S"),
            "duration": round(duration, 2),
            "keystrokes": self.current_keystrokes,
            "wpm": round(wpm, 2)
        }
        
        self._save_session(session_data)
        self.is_running = False
        return session_data

    def add_keystroke(self):
        if self.is_running:
            self.current_keystrokes += 1

    def calculate_wpm(self, keystrokes, duration_seconds):
        if duration_seconds <= 0:
            return 0
        minutes = duration_seconds / 60
        words = keystrokes / 5
        return words / minutes if minutes > 0 else 0

    def _save_session(self, data):
        with open(self.filename, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                data["date"],
                data["job_name"],
                data["start"],
                data["end"],
                data["duration"],
                data["keystrokes"],
                data["wpm"]
            ])

    def get_todays_sessions(self):
        today = datetime.now().strftime("%Y-%m-%d")
        sessions = []
        if not os.path.exists(self.filename):
            return sessions
            
        with open(self.filename, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["Tarih"] == today:
                    sessions.append(row)
        return sessions

    def get_todays_total(self):
        sessions = self.get_todays_sessions()
        return sum(int(s["Tuş Vuruşu"]) for s in sessions)

    def clear_todays_data(self):
        today = datetime.now().strftime("%Y-%m-%d")
        if not os.path.exists(self.filename):
            return
            
        rows = []
        with open(self.filename, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)
            for row in reader:
                if row[0] != today:
                    rows.append(row)
        
        with open(self.filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)

    def create_excel_dashboard(self):
        sessions = self.get_todays_sessions()
        if not sessions:
            return None
            
        today_str = datetime.now().strftime("%Y_%m_%d")
        excel_file = f"Analiz_Raporu_{today_str}.xlsx"
        
        workbook = xlsxwriter.Workbook(excel_file)
        dashboard = workbook.add_worksheet("Dashboard")
        raw_data = workbook.add_worksheet("Ham Veri")
        
        # Formatlar
        title_fmt = workbook.add_format({'bold': True, 'font_size': 20, 'font_color': '#2c3e50'})
        kpi_title_fmt = workbook.add_format({'bold': True, 'font_size': 12, 'bg_color': '#34495e', 'font_color': 'white', 'align': 'center', 'border': 1})
        kpi_val_fmt = workbook.add_format({'bold': True, 'font_size': 18, 'align': 'center', 'border': 1, 'font_color': '#2980b9'})
        header_fmt = workbook.add_format({'bold': True, 'bg_color': '#bdc3c7', 'border': 1})
        
        # Grid çizgilerini kapat
        dashboard.hide_gridlines(2)
        
        # Başlık
        dashboard.write('B2', f"KLAVYE ANALİZ GÜNLÜK DASHBOARD - {datetime.now().strftime('%d.%m.%Y')}", title_fmt)
        
        # KPI Hesaplama
        total_keys = sum(int(s["Tuş Vuruşu"]) for s in sessions)
        avg_wpm = sum(float(s["Tahmini WPM"]) for s in sessions) / len(sessions)
        total_duration = sum(float(s["Süre (Saniye)"]) for s in sessions) / 60 # Dakika
        
        # KPI Kartları
        dashboard.write('B4', "TOPLAM TUŞ", kpi_title_fmt)
        dashboard.write('B5', f"{total_keys:,}", kpi_val_fmt)
        
        dashboard.write('D4', "ORTALAMA WPM", kpi_title_fmt)
        dashboard.write('D5', f"{avg_wpm:.2f}", kpi_val_fmt)
        
        dashboard.write('F4', "TOPLAM SÜRE (DK)", kpi_title_fmt)
        dashboard.write('F5', f"{total_duration:.1f}", kpi_val_fmt)
        
        # İş Bazlı Detay Tablosu
        dashboard.write('B8', "İŞ BAZINDA DETAYLAR", workbook.add_format({'bold': True, 'font_size': 14}))
        headers = ["İş Adı", "Başlangıç", "Bitiş", "Süre (sn)", "Tuş", "WPM"]
        for col, h in enumerate(headers):
            dashboard.write(8, col + 1, h, header_fmt)
            
        for row, s in enumerate(sessions):
            dashboard.write(row + 9, 1, s["İş Adı"])
            dashboard.write(row + 9, 2, s["Başlangıç"])
            dashboard.write(row + 9, 3, s["Bitiş"])
            dashboard.write(row + 9, 4, float(s["Süre (Saniye)"]))
            dashboard.write(row + 9, 5, int(s["Tuş Vuruşu"]))
            dashboard.write(row + 9, 6, float(s["Tahmini WPM"]))
        
        # Ham Veri Sayfası
        headers = list(sessions[0].keys())
        for col, h in enumerate(headers):
            raw_data.write(0, col, h, header_fmt)
        for row, s in enumerate(sessions):
            for col, key in enumerate(headers):
                raw_data.write(row + 1, col, s[key])
        
        workbook.close()
        return excel_file
