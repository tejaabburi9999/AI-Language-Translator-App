import tkinter as tk
from tkinter import ttk

from deep_translator import GoogleTranslator


def fetch_supported_languages():
    try:
        languages = GoogleTranslator.get_supported_languages(as_dict=True)
        return {name.title(): code for code, name in languages.items()}
    except Exception:
        # Fallback list for common languages
        return {
            "English": "en",
            "Hindi": "hi",
            "Bengali": "bn",
            "Tamil": "ta",
            "Telugu": "te",
            "Marathi": "mr",
            "Gujarati": "gu",
            "Kannada": "kn",
            "Malayalam": "ml",
            "Punjabi": "pa",
            "Urdu": "ur",
            "Odia": "or",
            "Assamese": "as",
            "Sindhi": "sd",
            "Sinhala": "si",
            "English": "en",
            "Spanish": "es",
            "French": "fr",
            "German": "de",
            "Chinese (Simplified)": "zh-CN",
            "Japanese": "ja",
            "Korean": "ko",
            "Arabic": "ar",
            "Portuguese": "pt",
            "Russian": "ru",
            "Italian": "it",
        }


class TranslatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI-powered Language Translator")
        self.geometry("760x520")
        self.resizable(False, False)

        self.languages = fetch_supported_languages()
        self.language_names = sorted(self.languages.keys())

        self.source_var = tk.StringVar(value="Auto Detect")
        self.target_var = tk.StringVar(value="English")

        self.create_widgets()

    def create_widgets(self):
        title_label = ttk.Label(self, text="AI-powered Language Translator", font=("Segoe UI", 18, "bold"))
        title_label.pack(pady=12)

        controls_frame = ttk.Frame(self)
        controls_frame.pack(fill="x", padx=14)

        source_label = ttk.Label(controls_frame, text="Source language:")
        source_label.grid(row=0, column=0, padx=(0, 8), pady=8, sticky="w")

        self.source_menu = ttk.OptionMenu(
            controls_frame,
            self.source_var,
            self.source_var.get(),
            "Auto Detect",
            *self.language_names,
        )
        self.source_menu.grid(row=0, column=1, sticky="ew")

        target_label = ttk.Label(controls_frame, text="Target language:")
        target_label.grid(row=0, column=2, padx=(16, 8), pady=8, sticky="w")

        self.target_menu = ttk.OptionMenu(
            controls_frame,
            self.target_var,
            self.target_var.get(),
            *self.language_names,
        )
        self.target_menu.grid(row=0, column=3, sticky="ew")

        controls_frame.columnconfigure(1, weight=1)
        controls_frame.columnconfigure(3, weight=1)

        body_frame = ttk.Frame(self)
        body_frame.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        input_label = ttk.Label(body_frame, text="Enter text to translate:")
        input_label.pack(anchor="w", pady=(4, 4))

        self.input_text = tk.Text(body_frame, wrap="word", height=10, font=("Segoe UI", 11))
        self.input_text.pack(fill="both", expand=True, pady=(0, 10))

        button_frame = ttk.Frame(body_frame)
        button_frame.pack(fill="x", pady=(0, 10))

        translate_button = ttk.Button(button_frame, text="Translate", command=self.translate_text)
        translate_button.pack(side="left")

        clear_button = ttk.Button(button_frame, text="Clear", command=self.clear_fields)
        clear_button.pack(side="left", padx=8)

        output_label = ttk.Label(body_frame, text="Translated text:")
        output_label.pack(anchor="w", pady=(4, 4))

        self.output_text = tk.Text(body_frame, wrap="word", height=10, font=("Segoe UI", 11), state="normal")
        self.output_text.pack(fill="both", expand=True)

        self.status_label = ttk.Label(self, text="Select languages, enter text, then press Translate.", font=("Segoe UI", 10))
        self.status_label.pack(fill="x", padx=14, pady=(0, 8))

    def translate_text(self):
        source = self.source_var.get()
        target = self.target_var.get()
        text = self.input_text.get("1.0", tk.END).strip()

        if not text:
            self.status_label.config(text="Please enter text to translate.")
            return

        if source == target:
            self.status_label.config(text="Source and target languages must be different.")
            return

        try:
            source_code = None if source == "Auto Detect" else self.languages[source]
            target_code = self.languages[target]
            translator = GoogleTranslator(source=source_code or "auto", target=target_code)
            translated = translator.translate(text)

            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, translated)
            self.status_label.config(text=f"Translated from {source} to {target}.")
        except Exception as exc:
            self.output_text.delete("1.0", tk.END)
            self.status_label.config(text="Translation failed. Check your internet connection and language selection.")
            self.output_text.insert(tk.END, f"Error: {exc}")

    def clear_fields(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.source_var.set("Auto Detect")
        self.target_var.set("English")
        self.status_label.config(text="Select languages, enter text, then press Translate.")


if __name__ == "__main__":
    app = TranslatorApp()
    app.mainloop()
