import customtkinter as ctk
from pynput import keyboard
import threading
import time
import os
from datetime import timedelta
from stats_manager import StatsManager

# Görsel Ayarlar
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class KlavyeAnalizApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("KlavyeAnaliz Pro v1.2")
        self.geometry("500x750")
        self.stats = StatsManager()
        
        # Durum Değişkenleri
        self.running = False
        self.start_timer_val = 0
        self.total_keys_today = self.stats.get_todays_total()

        self._setup_ui()
        self._setup_listener()
        self.refresh_history()

    def _setup_ui(self):
        # Ana Konteyner
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_frame = ctk.CTkFrame(self, corner_radius=15, fg_color="#1a1c1e")
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)

        # Başlık Bölümü
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, pady=(15, 5), sticky="ew")
        self.header_frame.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(self.header_frame, text="KLAVYE ANALİZ PRO", 
                                        font=ctk.CTkFont(size=24, weight="bold"), text_color="#3498db")
        self.title_label.grid(row=0, column=0)
        
        self.total_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.total_frame.grid(row=1, column=0, pady=(0, 10))
        
        self.today_label = ctk.CTkLabel(self.total_frame, text=f"Bugün Toplam: {self.total_keys_today} Tuş", 
                                        font=ctk.CTkFont(size=14), text_color="#95a5a6")
        self.today_label.pack(side="left", padx=5)
        
        self.reset_all_btn = ctk.CTkButton(self.total_frame, text="↺", width=30, height=20, 
                                          fg_color="#34495e", hover_color="#c0392b", 
                                          command=self.reset_all_data)
        self.reset_all_btn.pack(side="left", padx=5)

        # Ana Sayaç Paneli
        self.counter_frame = ctk.CTkFrame(self.main_frame, corner_radius=10, fg_color="#2c3e50")
        self.counter_frame.grid(row=2, column=0, padx=30, pady=5, sticky="ew")
        self.counter_frame.grid_columnconfigure(0, weight=1)

        self.key_count_label = ctk.CTkLabel(self.counter_frame, text="0", 
                                            font=ctk.CTkFont(size=72, weight="bold"), 
                                            text_color="#2ecc71")
        self.key_count_label.grid(row=0, column=0, pady=(15, 0))
        
        self.unit_label = ctk.CTkLabel(self.counter_frame, text="MEVCUT İŞ TUŞ VURUŞU", 
                                      font=ctk.CTkFont(size=11, weight="bold"), text_color="#bdc3c7")
        self.unit_label.grid(row=1, column=0, pady=(0, 15))

        # İş Adı Giriş Alanı
        self.job_entry = ctk.CTkEntry(self.main_frame, placeholder_text="İş / Rapor Adı Giriniz...", 
                                     width=300, height=40, font=ctk.CTkFont(size=14))
        self.job_entry.grid(row=3, column=0, pady=15)

        # Alt İstatistikler
        self.stats_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.stats_frame.grid(row=4, column=0, pady=10)
        self.stats_frame.grid_columnconfigure((0, 1), weight=1)

        self.wpm_label = ctk.CTkLabel(self.stats_frame, text="WPM: 0.00", font=ctk.CTkFont(size=18, weight="bold"))
        self.wpm_label.grid(row=0, column=0, padx=20)

        self.time_label = ctk.CTkLabel(self.stats_frame, text="Süre: 00:00:00", font=ctk.CTkFont(size=18, weight="bold"))
        self.time_label.grid(row=0, column=1, padx=20)

        # Kontrol Butonları
        self.btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.btn_frame.grid(row=5, column=0, pady=10)

        self.start_button = ctk.CTkButton(self.btn_frame, text="BAŞLAT", command=self.toggle_session,
                                         fg_color="#27ae60", hover_color="#2ecc71", 
                                         font=ctk.CTkFont(weight="bold"), width=140, height=45)
        self.start_button.grid(row=0, column=0, padx=10)

        self.analysis_button = ctk.CTkButton(self.btn_frame, text="VERİ ANALİZİ", command=self.export_report,
                                            fg_color="#8e44ad", hover_color="#9b59b6", 
                                            font=ctk.CTkFont(weight="bold"), width=140, height=45)
        self.analysis_button.grid(row=0, column=1, padx=10)

        # Geçmiş İşler Listesi (Scrollable)
        self.history_title = ctk.CTkLabel(self.main_frame, text="GÜNLÜK İŞ GEÇMİŞİ", 
                                         font=ctk.CTkFont(size=12, weight="bold"), text_color="#7f8c8d")
        self.history_title.grid(row=6, column=0, pady=(15, 0))

        self.scroll_frame = ctk.CTkScrollableFrame(self.main_frame, width=400, height=180, fg_color="#161b22")
        self.scroll_frame.grid(row=7, column=0, padx=20, pady=(5, 15), sticky="nsew")

    def _setup_listener(self):
        self.listener = keyboard.Listener(on_press=self._on_press)
        self.listener.start()

    def _on_press(self, key):
        if self.running:
            self.stats.add_keystroke()

    def toggle_session(self):
        if not self.running:
            job_name = self.job_entry.get()
            self.running = True
            self.start_timer_val = time.time()
            self.stats.start_session(job_name)
            self.start_button.configure(text="DURDUR", fg_color="#f39c12", hover_color="#e67e22")
            self.job_entry.configure(state="disabled")
            self.update_ui_loop()
        else:
            self.running = False
            self.stats.stop_session()
            self.start_button.configure(text="BAŞLAT", fg_color="#27ae60", hover_color="#2ecc71")
            self.job_entry.configure(state="normal")
            self.total_keys_today = self.stats.get_todays_total()
            self.today_label.configure(text=f"Bugün Toplam: {self.total_keys_today} Tuş")
            self.refresh_history()

    def reset_all_data(self):
        if self.running:
            self.toggle_session()
        self.stats.clear_todays_data()
        self.total_keys_today = 0
        self.today_label.configure(text="Bugün Toplam: 0 Tuş")
        self.refresh_history()
        self.key_count_label.configure(text="0")
        self.wpm_label.configure(text="WPM: 0.00")
        self.time_label.configure(text="Süre: 00:00:00")

    def refresh_history(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        sessions = self.stats.get_todays_sessions()
        for s in reversed(sessions):
            item_frame = ctk.CTkFrame(self.scroll_frame, fg_color="#21262d", corner_radius=5)
            item_frame.pack(fill="x", pady=2, padx=5)
            
            # Anahtarların varlığını kontrol et (migrasyon hatası vb. karşı)
            job_name = s.get("İş Adı", "Bilinmeyen İş")
            key_count = s.get("Tuş Vuruşu", "0")
            duration_raw = s.get("Süre (Saniye)", "0")
            
            name_lbl = ctk.CTkLabel(item_frame, text=job_name, font=ctk.CTkFont(size=11, weight="bold"), width=150, anchor="w")
            name_lbl.pack(side="left", padx=10, pady=5)
            
            keys_lbl = ctk.CTkLabel(item_frame, text=f"{key_count} Tuş", font=ctk.CTkFont(size=11), text_color="#2ecc71")
            keys_lbl.pack(side="right", padx=10)
            
            try:
                mins = int(float(duration_raw) / 60)
            except (ValueError, TypeError):
                mins = 0
                
            time_lbl = ctk.CTkLabel(item_frame, text=f"{mins} dk", font=ctk.CTkFont(size=10), text_color="#bdc3c7")
            time_lbl.pack(side="right", padx=10)

    def export_report(self):
        file_path = self.stats.create_excel_dashboard()
        if file_path:
            os.startfile(file_path)

    def update_ui_loop(self):
        if self.running:
            self.key_count_label.configure(text=str(self.stats.current_keystrokes))
            elapsed = int(time.time() - self.start_timer_val)
            self.time_label.configure(text=f"Süre: {str(timedelta(seconds=elapsed))}")
            wpm = self.stats.calculate_wpm(self.stats.current_keystrokes, elapsed)
            self.wpm_label.configure(text=f"WPM: {wpm:.2f}")
            self.after(100, self.update_ui_loop)

if __name__ == "__main__":
    app = KlavyeAnalizApp()
    app.mainloop()
