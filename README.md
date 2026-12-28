<img width="1254" height="1254" alt="devrest" src="https://github.com/user-attachments/assets/6738eb52-2da6-4188-a7b3-ef8520be3b03" />


# DevRest ⏱️

أداة بسيطة ومفتوحة المصدر ببايثون لتنظيم وقت عمل وراحة المطورين وحماية العينين من الجلوس الطويل أمام الشاشة (الافتراضي: **45 دقيقة عمل** مقابل **20 دقيقة راحة**).

## 🇸🇦 النسخة العربية

### التحميل السريع (ملف `.exe`) 📥
إذا كنت مستخدماً عادياً أو مطوراً وتفضل تشغيل البرنامج مباشرة دون تثبيت بايثون، يمكنك تحميل النسخة الجاهزة **`devRest.exe`** من قسم **Releases** في صفحة المستودع على GitHub وتشغيلها فوراً.

### المميزات ✨

* واجهة داكنة أنيقة (`#0f172a`) مبنية باستخدام **CustomTkinter**.
* تنبيهات وإشعارات على نظام ويندوز عند بدء وقت الراحة أو العودة للعمل.
* نظام تسجيل دخول بسيط لتخصيص تجربة المطور وحفظ الاسم والأوقات محلياً في `user_data.json`.
* إمكانية تعديل الإعدادات الافتراضية بسهولة مباشرة من المتغيرات في بداية ملف `devRest.py`.
* أيقونة مستقلة للمشروع تظهر في النافذة وشريط المهام وملف التنفيذ `.exe`.

### طريقة التشغيل من الكود المصدري 🚀

1. **تثبيت المكتبات المطلوبة:**
   ```bash
   pip install customtkinter plyer pillow
   ```

2. **تشغيل البرنامج:**
   ```bash
   python devRest.py
   ```

### التخصيص ⚙️

يمكنك تعديل الأوقات الافتراضية أو الألوان مباشرة من القسم العلوي داخل ملف `devRest.py`:

* `DEFAULT_WORK_MINUTES`: مدة العمل بالدقائق (الافتراضي: `45`).
* `DEFAULT_BREAK_MINUTES`: مدة الراحة بالدقائق (الافتراضي: `20`).
* `BG_COLOR` / `CARD_COLOR` / `ACCENT_COLOR`: ألوان الواجهة.

### بناء ملف `.exe` على ويندوز 📦

لتحويل المشروع إلى ملف تنفيذي واحد مع الأيقونة باستخدام **PyInstaller**:

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon=devrest.ico --add-data "devrest.ico;." --collect-all customtkinter devRest.py
```

ستجد الملف النهائي داخل مجلد `dist/devRest.exe`.

> **ملاحظة:** قد تقوم بعض برامج الحماية بفحص سريع عند تشغيل ملف `.exe` جديد غير موقّع رقمياً ومبني بـ PyInstaller. يمكنك دائماً مراجعة الكود المصدري وتشغيله مباشرة عبر بايثون.

### المساهمة والتطوير 🤝

المشروع مفتوح المصدر ومتاح للجميع! يمكنك أخذ الكود (Fork)، وتعديله ليناسب جدولك، أو فتح Pull Request لإضافة ميزات جديدة.

---

## 🇬🇧 English Version

A simple, open-source Python tool designed to help developers manage their work and break times and protect their eyes from long screen sessions (default: **45 minutes work** / **20 minutes break**).

### Quick Download (`.exe` File) 📥
If you are a regular user or a developer who prefers to run the app directly without installing Python, you can download the ready-to-use **`devRest.exe`** from the **Releases** section on the GitHub repository and run it right away.

### Features ✨

* Sleek dark UI (`#0f172a`) built with **CustomTkinter**.
* Windows desktop notifications for break and back-to-work reminders.
* Simple login/setup screen to personalize the experience and save name & intervals locally in `user_data.json`.
* Easy customization directly via clear variables at the top of `devRest.py`.
* Custom project icon displayed in the window title bar, taskbar, and `.exe` file.

### Running from Source 🚀

1. **Install dependencies:**
   ```bash
   pip install customtkinter plyer pillow
   ```

2. **Run the app:**
   ```bash
   python devRest.py
   ```

### Customization ⚙️

You can change default intervals or colors directly at the top of `devRest.py`:

* `DEFAULT_WORK_MINUTES`: Work duration in minutes (default: `45`).
* `DEFAULT_BREAK_MINUTES`: Break duration in minutes (default: `20`).
* `BG_COLOR` / `CARD_COLOR` / `ACCENT_COLOR`: UI theme colors.

### Building `.exe` on Windows 📦

To package the project into a single executable with its icon using **PyInstaller**:

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon=devrest.ico --add-data "devrest.ico;." --collect-all customtkinter devRest.py
```

The final executable will be located at `dist/devRest.exe`.

> **Note:** Some antivirus programs may perform a quick scan on newly built, unsigned PyInstaller `.exe` files. You can always inspect the source code and run it directly with Python.

### Contributing 🤝

This project is open source and open to everyone! Feel free to fork the repository, customize it to fit your schedule, or open a Pull Request with improvements.
