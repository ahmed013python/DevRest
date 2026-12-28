import ctypes
import json
import os
import sys
import threading
import time
import customtkinter as ctk
from plyer import notification

# ==========================================
# الإعدادات الافتراضية (يمكن تعديلها بسهولة)
# ==========================================
DEFAULT_WORK_MINUTES = 45
DEFAULT_BREAK_MINUTES = 20
BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
ACCENT_COLOR = "#38bdf8"
DATA_FILE = "user_data.json"
ICON_ICO_FILE = "devrest.ico"
APP_USER_MODEL_ID = "DevRest.TimerApp.1"


def set_windows_app_id():
    """جعل ويندوز يعامل DevRest كتطبيق مستقل في شريط المهام والإشعارات"""
    if sys.platform == "win32":
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_USER_MODEL_ID)
        except Exception:
            pass


def resource_path(relative_path: str) -> str:
    """إرجاع المسار الصحيح للملف سواء أثناء التشغيل العادي أو داخل exe"""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path)


def load_user_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return None
    return None


def save_user_data(name: str, work_minutes: int, break_minutes: int):
    data = {
        "name": name,
        "work_minutes": work_minutes,
        "break_minutes": break_minutes,
    }
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


class DevRestApp(ctk.CTk):
    def __init__(self):
        set_windows_app_id()
        super().__init__()

        self.title("DevRest")
        self.geometry("410x385")
        self.resizable(False, False)
        self.configure(fg_color=BG_COLOR)

        self.ico_path = resource_path(ICON_ICO_FILE)
        self._apply_window_icon()

        self.is_running = False
        self.on_break = False

        self.user_data = load_user_data()
        if self.user_data:
            self.user_name = self.user_data.get("name", "مطور")
            self.work_minutes = self.user_data.get("work_minutes", DEFAULT_WORK_MINUTES)
            self.break_minutes = self.user_data.get("break_minutes", DEFAULT_BREAK_MINUTES)
            self.remaining_seconds = self.work_minutes * 60
            self._build_timer_ui()
        else:
            self._build_login_ui()

    def _apply_window_icon(self):
        if os.path.exists(self.ico_path):
            try:
                self.iconbitmap(self.ico_path)
                # إعادة تطبيق الأيقونة بعد اكتمال إنشاء النافذة لتثبيتها في شريط المهام
                self.after(200, lambda: self._safe_set_icon())
            except Exception:
                pass

    def _safe_set_icon(self):
        if os.path.exists(self.ico_path):
            try:
                self.iconbitmap(self.ico_path)
            except Exception:
                pass

    def _clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    # ==========================================
    # واجهة تسجيل الدخول والتخصيص
    # ==========================================
    def _build_login_ui(self):
        self._clear_window()

        ctk.CTkLabel(
            self,
            text="مرحباً بك في DevRest",
            font=("Segoe UI", 22, "bold"),
            text_color="#f8fafc",
        ).pack(pady=(20, 4))

        ctk.CTkLabel(
            self,
            text="أدخل اسمك وأوقاتك المفضلة لحفظها",
            font=("Segoe UI", 12),
            text_color="#94a3b8",
        ).pack(pady=(0, 12))

        form = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=14)
        form.pack(padx=28, fill="x", pady=4)

        ctk.CTkLabel(
            form,
            text="الاسم",
            font=("Segoe UI", 12, "bold"),
            text_color="#e2e8f0",
            anchor="w",
        ).pack(padx=16, pady=(12, 2), fill="x")

        self.name_entry = ctk.CTkEntry(
            form,
            placeholder_text="مثال: أحمد",
            height=32,
        )
        self.name_entry.pack(padx=16, pady=(0, 8), fill="x")

        ctk.CTkLabel(
            form,
            text="مدة العمل بالدقائق",
            font=("Segoe UI", 12, "bold"),
            text_color="#e2e8f0",
            anchor="w",
        ).pack(padx=16, pady=(2, 2), fill="x")

        self.work_entry = ctk.CTkEntry(
            form,
            placeholder_text=f"الافتراضي: {DEFAULT_WORK_MINUTES}",
            height=32,
        )
        self.work_entry.pack(padx=16, pady=(0, 8), fill="x")

        ctk.CTkLabel(
            form,
            text="مدة الراحة بالدقائق",
            font=("Segoe UI", 12, "bold"),
            text_color="#e2e8f0",
            anchor="w",
        ).pack(padx=16, pady=(2, 2), fill="x")

        self.break_entry = ctk.CTkEntry(
            form,
            placeholder_text=f"الافتراضي: {DEFAULT_BREAK_MINUTES}",
            height=32,
        )
        self.break_entry.pack(padx=16, pady=(0, 14), fill="x")

        self.error_label = ctk.CTkLabel(
            self,
            text="",
            font=("Segoe UI", 11),
            text_color="#f87171",
        )

        self.submit_btn = ctk.CTkButton(
            self,
            text="حفظ وبدء الاستخدام",
            font=("Segoe UI", 14, "bold"),
            fg_color=ACCENT_COLOR,
            text_color="#0f172a",
            hover_color="#7dd3fc",
            height=38,
            command=self._handle_login,
        )
        self.submit_btn.pack(padx=28, pady=(12, 16), fill="x")

    def _handle_login(self):
        name = self.name_entry.get().strip() or "مطور"
        work_text = self.work_entry.get().strip()
        break_text = self.break_entry.get().strip()

        try:
            work_min = int(work_text) if work_text else DEFAULT_WORK_MINUTES
            break_min = int(break_text) if break_text else DEFAULT_BREAK_MINUTES
            if work_min <= 0 or break_min <= 0:
                raise ValueError
        except ValueError:
            self.error_label.configure(text="يرجى إدخال أرقام صحيحة أكبر من صفر")
            self.error_label.pack(before=self.submit_btn, pady=(2, 0))
            return

        self.error_label.pack_forget()
        save_user_data(name, work_min, break_min)
        self.user_name = name
        self.work_minutes = work_min
        self.break_minutes = break_min
        self.remaining_seconds = self.work_minutes * 60
        self._build_timer_ui()

    # ==========================================
    # واجهة المؤقت الرئيسية
    # ==========================================
    def _build_timer_ui(self):
        self._clear_window()

        ctk.CTkLabel(
            self,
            text=f"أهلاً يا {self.user_name} 👋",
            font=("Segoe UI", 20, "bold"),
            text_color="#f8fafc",
        ).pack(pady=(22, 2))

        self.phase_label = ctk.CTkLabel(
            self,
            text="جاهز لبدء جلسة البرمجة",
            font=("Segoe UI", 13),
            text_color="#94a3b8",
        )
        self.phase_label.pack(pady=(0, 12))

        timer_card = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=14)
        timer_card.pack(padx=30, pady=6, fill="x")

        self.time_label = ctk.CTkLabel(
            timer_card,
            text="",
            font=("Consolas", 38, "bold"),
            text_color=ACCENT_COLOR,
        )
        self.time_label.pack(pady=16)

        self.toggle_btn = ctk.CTkButton(
            self,
            text="ابدأ المؤقت",
            font=("Segoe UI", 14, "bold"),
            fg_color=ACCENT_COLOR,
            text_color="#0f172a",
            hover_color="#7dd3fc",
            height=38,
            command=self.toggle_timer,
        )
        self.toggle_btn.pack(pady=(14, 8))

        ctk.CTkButton(
            self,
            text="تعديل الحساب والأوقات",
            font=("Segoe UI", 12),
            fg_color="transparent",
            border_width=1,
            border_color="#334155",
            text_color="#94a3b8",
            hover_color="#1e293b",
            height=30,
            command=self._open_settings,
        ).pack(pady=(4, 10))

        self._update_clock_label()

    def _open_settings(self):
        self.is_running = False
        self.on_break = False
        self._build_login_ui()

    def _send_notification(self, title: str, message: str):
        icon_arg = self.ico_path if os.path.exists(self.ico_path) else ""
        try:
            notification.notify(
                title=title,
                message=message,
                app_name="DevRest",
                app_icon=icon_arg,
                timeout=10,
            )
        except Exception as err:
            print(f"تعذر إرسال الإشعار: {err}")

    def toggle_timer(self):
        if not self.is_running:
            self.is_running = True
            self.toggle_btn.configure(text="إيقاف مؤقت")
            threading.Thread(target=self._run_loop, daemon=True).start()
        else:
            self.is_running = False
            self.toggle_btn.configure(text="استئناف")

    def _run_loop(self):
        while self.is_running:
            if self.remaining_seconds > 0:
                time.sleep(1)
                if not self.is_running:
                    break
                self.remaining_seconds -= 1
                self.after(0, self._update_clock_label)
            else:
                if not self.on_break:
                    self.on_break = True
                    self.remaining_seconds = self.break_minutes * 60
                    self.after(0, self._update_clock_label)
                    self._send_notification(
                        "DevRest - وقت الراحة",
                        f"أحسنت يا {self.user_name}! خذ راحة لمدة {self.break_minutes} دقيقة.",
                    )
                else:
                    self.on_break = False
                    self.remaining_seconds = self.work_minutes * 60
                    self.after(0, self._update_clock_label)
                    self._send_notification(
                        "DevRest - عودة للعمل",
                        f"انتهت الراحة يا {self.user_name}! لنبدأ {self.work_minutes} دقيقة من التركيز.",
                    )

    def _update_clock_label(self):
        mins, secs = divmod(max(self.remaining_seconds, 0), 60)
        self.time_label.configure(text=f"{mins:02d}:{secs:02d}")
        if not self.is_running and self.remaining_seconds == self.work_minutes * 60 and not self.on_break:
            self.phase_label.configure(text="جاهز لبدء جلسة البرمجة")
        elif self.on_break:
            self.phase_label.configure(text="وضع الراحة - ابتعد عن الشاشة")
        else:
            self.phase_label.configure(text="وضع العمل والتركيز")


if __name__ == "__main__":
    app = DevRestApp()
    app.mainloop()