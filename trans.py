# from tkinter import *
# from googletrans import Translator

# # -----------------------------
# # Colors & Styling
# # -----------------------------
# BG_COLOR = "#f0f4f8"          # Soft background
# CARD_COLOR = "#ffffff"        # White card background
# BTN_COLOR = "#4a90e2"         # Blue button
# BTN_HOVER = "#357ABD"         # Darker blue
# FONT_TITLE = ("Arial", 16, "bold")
# FONT_NORMAL = ("Arial", 12)
# FONT_BTN = ("Arial", 12, "bold")

# # -----------------------------
# # Main Window
# # -----------------------------
# root = Tk()
# root.title("Professional Language Translation Tool")
# root.geometry("650x550")
# root.config(bg=BG_COLOR)

# translator = Translator()

# # -----------------------------
# # Hover Effect for Button
# # -----------------------------
# def on_enter(e):
#     translate_button["background"] = BTN_HOVER

# def on_leave(e):
#     translate_button["background"] = BTN_COLOR

# # -----------------------------
# # Translate Function
# # -----------------------------
# def translate_text():
#     text = input_box.get("1.0", END)
#     result = translator.translate(text, src=src_lang.get(), dest=dest_lang.get())
#     output_box.delete("1.0", END)
#     output_box.insert(END, result.text)

# # -----------------------------
# # Full Language List (Name → Code)
# # -----------------------------
# languages_full = {
#     "English": "en",
#     "Hindi": "hi",
#     "Urdu": "ur",
#     "Arabic": "ar",
#     "French": "fr",
#     "German": "de",
#     "Spanish": "es",
#     "Chinese (Simplified)": "zh-cn",
#     "Japanese": "ja",
#     "Korean": "ko",
# }

# # -----------------------------
# # Title Header
# # -----------------------------
# title_label = Label(root, text="🌍 Language Translator", font=FONT_TITLE, bg=BG_COLOR)
# title_label.pack(pady=10)

# # -----------------------------
# # Main Card Frame
# # -----------------------------
# card = Frame(root, bg=CARD_COLOR, bd=2, relief="groove")
# card.pack(pady=10, padx=20, fill=BOTH, expand=True)

# # -----------------------------
# # Input Text
# # -----------------------------
# Label(card, text="Enter Text:", font=FONT_NORMAL, bg=CARD_COLOR).pack(pady=5)
# input_box = Text(card, height=7, width=60, font=("Arial", 11), bd=1, relief="solid")
# input_box.pack(pady=5)

# # -----------------------------
# # Language Dropdowns
# # -----------------------------
# dropdown_frame = Frame(card, bg=CARD_COLOR)
# dropdown_frame.pack(pady=10)

# # Source Language
# Label(dropdown_frame, text="From:", font=FONT_NORMAL, bg=CARD_COLOR).grid(row=0, column=0, padx=10)
# src_lang = StringVar()
# src_lang.set("en")  # default English

# OptionMenu(dropdown_frame, src_lang, *languages_full.values()).grid(row=0, column=1)

# # Target Language
# Label(dropdown_frame, text="To:", font=FONT_NORMAL, bg=CARD_COLOR).grid(row=0, column=2, padx=20)
# dest_lang = StringVar()
# dest_lang.set("hi")  # default Hindi

# OptionMenu(dropdown_frame, dest_lang, *languages_full.values()).grid(row=0, column=3)

# # -----------------------------
# # Translate Button
# # -----------------------------
# translate_button = Button(card, text="Translate", command=translate_text,
#                           font=FONT_BTN, bg=BTN_COLOR, fg="white", relief="flat", padx=15, pady=5)
# translate_button.pack(pady=10)

# translate_button.bind("<Enter>", on_enter)
# translate_button.bind("<Leave>", on_leave)

# # -----------------------------
# # Output Text
# # -----------------------------
# Label(card, text="Translated Text:", font=FONT_NORMAL, bg=CARD_COLOR).pack(pady=5)
# output_box = Text(card, height=7, width=60, font=("Arial", 11), bd=1, relief="solid")
# output_box.pack(pady=5)

# # -----------------------------
# # Start Window
# # -----------------------------
# root.mainloop()


# from tkinter import *
# from googletrans import Translator

# # -----------------------------
# # STYLING CONFIGURATION
# # -----------------------------
# BG_COLOR = "#E8ECF1"           # professional light grey
# CARD_COLOR = "#FFFFFF"         # clean white card
# PRIMARY_COLOR = "#0047AB"      # UK corporate blue
# PRIMARY_HOVER = "#003B8B"      # darker hover
# TEXT_COLOR = "#2A2A2A"         # dark professional text
# FONT_TITLE = ("Segoe UI", 20, "bold")
# FONT_LABEL = ("Segoe UI", 12)
# FONT_BTN = ("Segoe UI", 12, "bold")
# FONT_BOX = ("Segoe UI", 11)

# # -----------------------------
# # TRANSLATOR
# # -----------------------------
# translator = Translator()

# # -----------------------------
# # CREATE MAIN WINDOW
# # -----------------------------
# root = Tk()
# root.title("Professional Language Translator — UK Edition")
# root.geometry("750x650")
# root.config(bg=BG_COLOR)

# # -----------------------------
# # LANGUAGES — FULL FORM SHOWN, SHORT FORM USED INTERNALLY
# # -----------------------------
# languages_full = {
#     "English": "en",
#     "Hindi": "hi",
#     "Urdu": "ur",
#     "Arabic": "ar",
#     "French": "fr",
#     "German": "de",
#     "Spanish": "es",
#     "Italian": "it",
#     "Chinese (Simplified)": "zh-cn",
#     "Japanese": "ja",
#     "Korean": "ko",
# }

# full_language_names = list(languages_full.keys())

# # -----------------------------
# # HOVER EFFECTS
# # -----------------------------
# def on_enter(e):
#     translate_btn.config(bg=PRIMARY_HOVER)

# def on_leave(e):
#     translate_btn.config(bg=PRIMARY_COLOR)

# # -----------------------------
# # TRANSLATE FUNCTION
# # -----------------------------
# def translate_text():
#     text = input_box.get("1.0", END)
    
#     src_name = src_lang.get()
#     dest_name = dest_lang.get()
    
#     src_code = languages_full[src_name]
#     dest_code = languages_full[dest_name]

#     translated = translator.translate(text, src=src_code, dest=dest_code)

#     output_box.delete("1.0", END)
#     output_box.insert(END, translated.text)

# # -----------------------------
# # HEADER SECTION
# # -----------------------------
# title = Label(
#     root,
#     text="🌐 Professional Language Translator",
#     bg=BG_COLOR,
#     fg=PRIMARY_COLOR,
#     font=FONT_TITLE
# )
# title.pack(pady=15)

# # MAIN WHITE CARD
# card = Frame(root, bg=CARD_COLOR, bd=2, relief="groove")
# card.pack(pady=10, padx=20, fill=BOTH, expand=True)

# # -----------------------------
# # INPUT LABEL + BOX
# # -----------------------------
# Label(card, text="Enter your text below:", bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_LABEL)\
#     .pack(pady=8)

# input_box = Text(card, height=8, width=70, font=FONT_BOX, bd=2, relief="solid")
# input_box.pack(pady=5)

# # -----------------------------
# # LANGUAGE DROPDOWNS
# # -----------------------------
# dropdown_frame = Frame(card, bg=CARD_COLOR)
# dropdown_frame.pack(pady=15)

# # From Language
# Label(dropdown_frame, text="Translate From:", bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_LABEL)\
#     .grid(row=0, column=0, padx=10)

# src_lang = StringVar()
# src_lang.set("English")  # default

# OptionMenu(dropdown_frame, src_lang, *full_language_names)\
#     .grid(row=0, column=1, padx=10)

# # To Language
# Label(dropdown_frame, text="Translate To:", bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_LABEL)\
#     .grid(row=0, column=2, padx=20)

# dest_lang = StringVar()
# dest_lang.set("Hindi")  # default

# OptionMenu(dropdown_frame, dest_lang, *full_language_names)\
#     .grid(row=0, column=3, padx=10)

# # -----------------------------
# # TRANSLATE BUTTON
# # -----------------------------
# translate_btn = Button(
#     card,
#     text="Translate Text",
#     command=translate_text,
#     bg=PRIMARY_COLOR,
#     fg="white",
#     font=FONT_BTN,
#     padx=20,
#     pady=8,
#     relief="flat",
#     cursor="hand2"
# )
# translate_btn.pack(pady=10)

# translate_btn.bind("<Enter>", on_enter)
# translate_btn.bind("<Leave>", on_leave)

# # -----------------------------
# # OUTPUT LABEL + BOX
# # -----------------------------
# Label(card, text="Translated Output:", bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_LABEL)\
#     .pack(pady=8)

# output_box = Text(card, height=8, width=70, font=FONT_BOX, bd=2, relief="solid")
# output_box.pack(pady=5)

# # -----------------------------
# # RUN THE APP
# # -----------------------------
# root.mainloop()



# from tkinter import *
# from googletrans import Translator
# import pyttsx3

# # -----------------------------
# # TRANSLATOR & TTS Engine
# # -----------------------------
# translator = Translator()
# engine = pyttsx3.init()

# # -----------------------------
# # LANGUAGE MAP (Full Name → Hidden Code)
# # -----------------------------
# languages = {
#     "English": "en",
#     "Hindi": "hi",
#     "Urdu": "ur",
#     "Arabic": "ar",
#     "French": "fr",
#     "German": "de",
#     "Spanish": "es",
#     "Italian": "it",
#     "Chinese (Simplified)": "zh-cn",
#     "Japanese": "ja",
#     "Korean": "ko"
# }

# language_names = list(languages.keys())

# # -----------------------------
# # LIGHT MODE COLORS
# # -----------------------------
# LIGHT_BG = "#E6EBF5"
# LIGHT_CARD = "#FFFFFF"
# LIGHT_TEXT = "#1E1E1E"
# LIGHT_BUTTON = "#1B5EAB"
# LIGHT_BUTTON_HOVER = "#144A87"
# LIGHT_ACCENT = "#28A745"

# # -----------------------------
# # DARK MODE COLORS
# # -----------------------------
# DARK_BG = "#1E1E1E"
# DARK_CARD = "#2D2D2D"
# DARK_TEXT = "#F1F1F1"
# DARK_BUTTON = "#3A82F7"
# DARK_BUTTON_HOVER = "#2F6AD1"
# DARK_ACCENT = "#3DDC84"

# # -----------------------------
# # START IN LIGHT MODE
# # -----------------------------
# THEME = "light"

# def get_color(name):
#     if THEME == "light":
#         return {
#             "bg": LIGHT_BG,
#             "card": LIGHT_CARD,
#             "text": LIGHT_TEXT,
#             "btn": LIGHT_BUTTON,
#             "btn_hover": LIGHT_BUTTON_HOVER,
#             "accent": LIGHT_ACCENT
#         }[name]
#     else:
#         return {
#             "bg": DARK_BG,
#             "card": DARK_CARD,
#             "text": DARK_TEXT,
#             "btn": DARK_BUTTON,
#             "btn_hover": DARK_BUTTON_HOVER,
#             "accent": DARK_ACCENT
#         }[name]

# # -----------------------------
# # MAIN WINDOW
# # -----------------------------
# root = Tk()
# root.title("🌐 Language Translator")
# root.geometry("900x780")

# # -----------------------------
# # APPLY THEME COLORS TO UI
# # -----------------------------
# def apply_theme():
#     bg = get_color("bg")
#     card_color = get_color("card")
#     text_color = get_color("text")
#     btn_color = get_color("btn")
#     accent = get_color("accent")

#     root.config(bg=bg)
#     title.config(bg=bg, fg=btn_color)

#     card.config(bg=card_color)
#     input_label.config(bg=card_color, fg=text_color)
#     output_label.config(bg=card_color, fg=text_color)
#     lang_frame.config(bg=card_color)

#     translate_btn.config(bg=btn_color, fg="white")
#     speak_btn.config(bg=accent, fg="white")
#     mode_btn.config(bg=btn_color, fg="white")

#     input_box.config(bg="white" if THEME == "light" else "#3C3C3C", fg=text_color)
#     output_box.config(bg="white" if THEME == "light" else "#3C3C3C", fg=text_color)

# # -----------------------------
# # HOVER EFFECTS
# # -----------------------------
# def on_enter_btn(e):
#     translate_btn.config(bg=get_color("btn_hover"))

# def on_leave_btn(e):
#     translate_btn.config(bg=get_color("btn"))

# # -----------------------------
# # DARK/LIGHT MODE TOGGLE
# # -----------------------------
# def toggle_mode():
#     global THEME
#     THEME = "dark" if THEME == "light" else "light"
#     mode_btn.config(text="🌞 Light Mode" if THEME == "dark" else "🌙 Dark Mode")
#     apply_theme()

# # -----------------------------
# # TRANSLATE
# # -----------------------------
# def translate_text():
#     text = input_box.get("1.0", END)
#     src_code = languages[src_lang.get()]
#     dest_code = languages[dest_lang.get()]

#     translated = translator.translate(text, src=src_code, dest=dest_code)

#     output_box.delete("1.0", END)
#     output_box.insert(END, translated.text)

# # -----------------------------
# # TEXT-TO-SPEECH
# # -----------------------------
# def speak_text():
#     text = output_box.get("1.0", END)
#     engine.say(text)
#     engine.runAndWait()

# # -----------------------------
# # UI ELEMENTS
# # -----------------------------
# title = Label(root, text="🌐 Language Translator",
#               font=("Segoe UI", 24, "bold"))

# title.pack(pady=15)

# mode_btn = Button(root, text="🌙 Dark Mode", command=toggle_mode,
#                   font=("Segoe UI", 12, "bold"), relief="flat", padx=15, pady=5)
# mode_btn.pack(pady=5)

# card = Frame(root, bd=3, relief="groove")
# card.pack(pady=12, padx=25, fill=BOTH, expand=True)

# # Input
# input_label = Label(card, text="Enter text:", font=("Segoe UI", 13, "bold"))
# input_label.pack(pady=5)

# input_box = Text(card, height=8, width=90, font=("Segoe UI", 11), relief="solid", bd=2)
# input_box.pack(pady=5)

# # Language selection
# lang_frame = Frame(card)
# lang_frame.pack(pady=15)

# Label(lang_frame, text="Translate From:", font=("Segoe UI", 12)).grid(row=0, column=0, padx=10)
# src_lang = StringVar()
# src_lang.set("English")
# OptionMenu(lang_frame, src_lang, *language_names).grid(row=0, column=1, padx=10)

# Label(lang_frame, text="Translate To:", font=("Segoe UI", 12)).grid(row=0, column=2, padx=20)
# dest_lang = StringVar()
# dest_lang.set("Hindi")
# OptionMenu(lang_frame, dest_lang, *language_names).grid(row=0, column=3, padx=10)

# # Buttons
# translate_btn = Button(card, text="Translate Text", command=translate_text,
#                        font=("Segoe UI", 13, "bold"), relief="flat", padx=25, pady=8)
# translate_btn.pack(pady=12)

# translate_btn.bind("<Enter>", on_enter_btn)
# translate_btn.bind("<Leave>", on_leave_btn)

# # Output
# output_label = Label(card, text="Translated Output:", font=("Segoe UI", 13, "bold"))
# output_label.pack(pady=5)

# output_box = Text(card, height=8, width=90, font=("Segoe UI", 11), relief="solid", bd=2)
# output_box.pack(pady=5)

# # Speak Button
# speak_btn = Button(card, text="🔊 Speak Output", command=speak_text,
#                    font=("Segoe UI", 12, "bold"), relief="flat", padx=20, pady=7)
# speak_btn.pack(pady=10)

# # -----------------------------
# # APPLY THEME FIRST TIME
# # -----------------------------
# apply_theme()

# # -----------------------------
# # RUN APP
# # -----------------------------
# root.mainloop()



"""
main.py - Premium Single-file Language Translator App (Light/Dark, Splash, PDF export, TTS)

Dependencies:
    pip install googletrans==4.0.0-rc1 pyttsx3 reportlab

Run:
    python main.py
"""

# import base64
# import threading
# import time
# from tkinter import *
# from tkinter import ttk, messagebox, filedialog
# from googletrans import Translator
# import pyttsx3
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas

# # ----------------------------
# # Hidden internal language-code storage (encoded) - you will NOT see "en", "hi" etc. in plain text
# # Each language full name is visible; codes are base64-encoded so they are not immediately readable.
# # ----------------------------
# _encoded_codes = {
#     "English": "ZW4=",                # "en" base64
#     "Hindi": "aGk=",                  # "hi"
#     "Urdu": "dXI=",                   # "ur"
#     "Arabic": "YXI=",                 # "ar"
#     "French": "ZnI=",                 # "fr"
#     "German": "ZGU=",                 # "de"
#     "Spanish": "ZXM=",                # "es"
#     "Italian": "aXQ=",                # "it"
#     "Chinese (Simplified)": "enhjbi0=", # "zh-cn" -> "zh-cn" base64
#     "Japanese": "amE=",               # "ja"
#     "Korean": "a28="                  # "ko"
# }

# def _decode_code(name):
#     # decode the base64 code for the given full language name
#     b = _encoded_codes.get(name)
#     if not b:
#         return None
#     return base64.b64decode(b).decode("utf-8")

# # ----------------------------
# # App core objects
# # ----------------------------
# translator = Translator()
# tts_engine = pyttsx3.init()

# # Configure TTS voice properties (platform dependent)
# try:
#     tts_engine.setProperty('rate', 160)
#     volume = tts_engine.getProperty('volume')
#     tts_engine.setProperty('volume', min(1.0, max(0.0, volume)))
# except Exception:
#     pass

# # ----------------------------
# # UI / Theme variables
# # ----------------------------
# THEME = "light"  # default

# LIGHT = {
#     "bg": "#eef3fb",
#     "card": "#ffffff",
#     "text": "#1f2937",
#     "muted": "#6b7280",
#     "accent": "#1f6feb",  # blue
#     "accent_hover": "#1557c7",
#     "success": "#16a34a",
# }

# DARK = {
#     "bg": "#0b1220",
#     "card": "#0f1724",
#     "text": "#f3f4f6",
#     "muted": "#94a3b8",
#     "accent": "#3b82f6",
#     "accent_hover": "#2563eb",
#     "success": "#22c55e",
# }

# def color(name):
#     return LIGHT[name] if THEME == "light" else DARK[name]

# # ----------------------------
# # Create main window
# # ----------------------------
# root = Tk()
# root.title("🌐 Language Translator")
# root.geometry("980x800")
# root.minsize(880,700)

# # ----------------------------
# # Splash Screen (animated text logo)
# # ----------------------------
# def show_splash_then_main():
#     splash = Toplevel(root)
#     splash.overrideredirect(True)
#     splash.geometry("560x280+{}+{}".format(
#         (root.winfo_screenwidth() // 2) - 280,
#         (root.winfo_screenheight() // 2) - 140
#     ))
#     # simple animation on canvas (moving dots + name)
#     s_canvas = Canvas(splash, width=560, height=280, highlightthickness=0, bg="#0b1220")
#     s_canvas.pack(fill=BOTH, expand=True)
#     title_text = s_canvas.create_text(280, 90, text="Language Translator", fill="#7dd3fc",
#                                       font=("Segoe UI", 30, "bold"))
#     subtitle_text = s_canvas.create_text(280, 140, text="Building your translation — please wait...",
#                                          fill="#94a3b8", font=("Segoe UI", 12))
#     dots = []
#     for i in range(5):
#         dot = s_canvas.create_oval(220 + i*18, 200, 232 + i*18, 212, fill="#60a5fa", outline="")
#         dots.append(dot)
#     splash.update()

#     # animate the dots
#     for _ in range(45):
#         for i, dot in enumerate(dots):
#             s_canvas.move(dot, 0, -6 if (i%2==0) else -3)
#         splash.update()
#         time.sleep(0.02)
#         for i, dot in enumerate(dots):
#             s_canvas.move(dot, 0, 6 if (i%2==0) else 3)
#         splash.update()
#         time.sleep(0.02)
#     splash.destroy()

# # Run splash before main loads (in thread so root doesn't hang)
# root.withdraw()
# t = threading.Thread(target=lambda: (show_splash_then_main(), root.deiconify()), daemon=True)
# t.start()

# # ----------------------------
# # Build main UI layout
# # ----------------------------
# main_frame = Frame(root)
# main_frame.pack(fill=BOTH, expand=True)

# # header frame
# header = Frame(main_frame)
# header.pack(fill=X, padx=22, pady=(14,8))

# title_label = Label(header, text="🌐 Language Translator", font=("Segoe UI", 26, "bold"))
# title_label.pack(side=LEFT, padx=(6,12))

# subtitle_label = Label(header, text="Beautiful UI — Light / Dark • PDF export • TTS • Auto-detect",
#                        font=("Segoe UI", 10))
# subtitle_label.pack(side=LEFT, padx=6, pady=(18,0))

# # theme toggle button
# def toggle_theme():
#     global THEME
#     THEME = "dark" if THEME == "light" else "light"
#     mode_btn.config(text="🌙 Dark Mode" if THEME == "light" else "🌞 Light Mode")
#     apply_theme()

# mode_btn = Button(header, text="🌙 Dark Mode", command=toggle_theme, relief="flat", padx=12, pady=6)
# mode_btn.pack(side=RIGHT, padx=8, pady=6)

# # top control frame
# control_frame = Frame(main_frame)
# control_frame.pack(fill=X, padx=22, pady=(0,12))

# # Quick utility buttons
# def copy_output():
#     txt = output_text.get("1.0", END).strip()
#     if txt:
#         root.clipboard_clear()
#         root.clipboard_append(txt)
#         show_toast("Copied to clipboard")

# def clear_all():
#     input_text.delete("1.0", END)
#     output_text.delete("1.0", END)
#     show_toast("Cleared")

# def swap_languages():
#     a = from_var.get()
#     b = to_var.get()
#     from_var.set(b)
#     to_var.set(a)
#     show_toast("Languages swapped")

# copy_btn = Button(control_frame, text="Copy", command=copy_output, relief="flat", padx=12, pady=6)
# copy_btn.pack(side=RIGHT, padx=6)
# clear_btn = Button(control_frame, text="Clear", command=clear_all, relief="flat", padx=12, pady=6)
# clear_btn.pack(side=RIGHT, padx=6)
# swap_btn = Button(control_frame, text="Swap Languages", command=swap_languages, relief="flat", padx=12, pady=6)
# swap_btn.pack(side=RIGHT, padx=6)

# # main card
# card = Frame(main_frame, bd=2, relief="groove")
# card.pack(fill=BOTH, expand=True, padx=22, pady=8)

# # Input area
# left_frame = Frame(card)
# left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=18, pady=18)

# lbl_input = Label(left_frame, text="Enter text to translate", font=("Segoe UI", 12, "bold"))
# lbl_input.pack(anchor="w")
# input_text = Text(left_frame, height=15, wrap=WORD, font=("Segoe UI", 11), bd=2, relief="solid")
# input_text.pack(fill=BOTH, expand=True, pady=(6,10))

# # Auto-detect checkbox
# detect_var = IntVar()
# detect_check = Checkbutton(left_frame, text="Auto-detect input language", variable=detect_var)
# detect_check.pack(anchor="w")

# # Controls under input
# input_controls = Frame(left_frame)
# input_controls.pack(fill=X, pady=(8,0))
# label_from = Label(input_controls, text="From:", font=("Segoe UI", 10, "bold"))
# label_from.grid(row=0, column=0, padx=(0,8), pady=2)
# from_var = StringVar()
# from_choices = list(_encoded_codes.keys())  # full names
# from_var.set(from_choices[0])
# from_menu = ttk.Combobox(input_controls, textvariable=from_var, values=from_choices, state="readonly", width=24)
# from_menu.grid(row=0, column=1, padx=6)

# label_to = Label(input_controls, text="To:", font=("Segoe UI", 10, "bold"))
# label_to.grid(row=0, column=2, padx=(18,8))
# to_var = StringVar()
# to_choices = list(_encoded_codes.keys())
# to_var.set(to_choices[1])
# to_menu = ttk.Combobox(input_controls, textvariable=to_var, values=to_choices, state="readonly", width=24)
# to_menu.grid(row=0, column=3, padx=6)

# # Translate button and spinner
# action_frame = Frame(left_frame)
# action_frame.pack(fill=X, pady=(12,6))

# translate_btn = Button(action_frame, text="Translate", padx=18, pady=8, relief="flat")
# translate_btn.pack(side=LEFT)
# def on_enter_btn(e): translate_btn.config(bg=color("accent_hover"))
# def on_leave_btn(e): translate_btn.config(bg=color("accent"))

# translate_btn.bind("<Enter>", on_enter_btn)
# translate_btn.bind("<Leave>", on_leave_btn)

# # progress label
# progress_label = Label(action_frame, text="", font=("Segoe UI", 10))
# progress_label.pack(side=LEFT, padx=12)

# # Right side: output & controls
# right_frame = Frame(card, width=420)
# right_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=18, pady=18)

# lbl_output = Label(right_frame, text="Translated output", font=("Segoe UI", 12, "bold"))
# lbl_output.pack(anchor="w")
# output_text = Text(right_frame, height=15, wrap=WORD, font=("Segoe UI", 11), bd=2, relief="solid")
# output_text.pack(fill=BOTH, expand=True, pady=(6,10))

# # Buttons under output
# out_controls = Frame(right_frame)
# out_controls.pack(fill=X, pady=(8,0))

# def speak_output():
#     txt = output_text.get("1.0", END).strip()
#     if not txt:
#         show_toast("Nothing to speak")
#         return
#     threading.Thread(target=lambda: (tts_engine.say(txt), tts_engine.runAndWait()), daemon=True).start()

# speak_btn = Button(out_controls, text="🔊 Speak", command=speak_output, relief="flat")
# speak_btn.pack(side=LEFT, padx=6)

# def export_pdf():
#     txt = output_text.get("1.0", END).strip()
#     if not txt:
#         show_toast("Nothing to export")
#         return
#     # ask for file
#     f = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF file", "*.pdf")], title="Save translation as PDF")
#     if not f:
#         return
#     try:
#         c = canvas.Canvas(f, pagesize=A4)
#         width, height = A4
#         margin = 50
#         text_obj = c.beginText(margin, height - margin)
#         text_obj.setFont("Helvetica", 12)
#         # write title
#         text_obj.textLine("Translated Text")
#         text_obj.moveCursor(0, 12)
#         text_obj.textLine("-----------------------------------------------------")
#         text_obj.moveCursor(0, 14)
#         # write the translated text, wrap manually
#         lines = txt.splitlines()
#         for line in lines:
#             wrapped = _wrap_text(line, 80)
#             for wline in wrapped:
#                 text_obj.textLine(wline)
#         c.drawText(text_obj)
#         c.save()
#         show_toast("PDF saved")
#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to save PDF: {e}")

# pdf_btn = Button(out_controls, text="📄 Export PDF", command=export_pdf, relief="flat")
# pdf_btn.pack(side=LEFT, padx=6)

# copy_btn2 = Button(out_controls, text="Copy", command=copy_output, relief="flat")
# copy_btn2.pack(side=LEFT, padx=6)

# # small status area
# status_bar = Label(root, text="Ready", bd=0, anchor="w", font=("Segoe UI", 9))
# status_bar.pack(fill=X, side=BOTTOM)

# # ----------------------------
# # Helper functions
# # ----------------------------
# def _wrap_text(text, width):
#     # naive wrap
#     words = text.split(' ')
#     lines = []
#     cur = ""
#     for w in words:
#         if len(cur) + len(w) + 1 <= width:
#             cur = (cur + " " + w).strip()
#         else:
#             lines.append(cur)
#             cur = w
#     if cur:
#         lines.append(cur)
#     return lines

# def show_toast(msg, timeout=1800):
#     # updates status bar briefly
#     status_bar.config(text=msg)
#     root.after(timeout, lambda: status_bar.config(text="Ready"))

# # ----------------------------
# # Translate logic (runs in thread)
# # ----------------------------
# def _translate_task():
#     text = input_text.get("1.0", END).strip()
#     if not text:
#         show_toast("Enter text to translate")
#         return
#     # UI updates
#     progress_label.config(text="Translating...")
#     translate_btn.config(state=DISABLED)
#     try:
#         if detect_var.get():
#             # let translator detect language
#             detected = translator.detect(text)
#             detected_lang_name = _lang_name_from_code(detected.lang)
#             if detected_lang_name:
#                 from_var.set(detected_lang_name)
#         src_name = from_var.get()
#         dest_name = to_var.get()
#         src_code = _decode_code(src_name)
#         dest_code = _decode_code(dest_name)
#         # perform translation
#         result = translator.translate(text, src=src_code, dest=dest_code)
#         output_text.delete("1.0", END)
#         output_text.insert(END, result.text)
#         show_toast("Translation complete")
#     except Exception as e:
#         messagebox.showerror("Translation Error", str(e))
#     finally:
#         translate_btn.config(state=NORMAL)
#         progress_label.config(text="")

# def do_translate():
#     threading.Thread(target=_translate_task, daemon=True).start()

# translate_btn.config(command=do_translate)

# # helper for mapping detected code to full name (reverse of hidden codes)
# def _lang_name_from_code(code):
#     # code might be like 'en' or 'zh-cn'
#     for name, enc in _encoded_codes.items():
#         decoded = base64.b64decode(enc).decode()
#         if decoded.lower() == code.lower():
#             return name
#     return None

# # ----------------------------
# # Styling helper - apply theme
# # ----------------------------
# def apply_theme():
#     root.config(bg=color("bg"))
#     title_label.config(bg=color("bg"), fg=color("accent"))
#     subtitle_label.config(bg=color("bg"), fg=color("muted"))
#     mode_btn.config(bg=color("card"), fg=color("text"), activebackground=color("card"))
#     card.config(bg=color("card"))
#     # left
#     lbl_input.config(bg=color("card"), fg=color("text"))
#     input_text.config(bg="#ffffff" if THEME=="light" else "#0b1320", fg=color("text"), insertbackground=color("text"))
#     detect_check.config(bg=color("card"), fg=color("muted"), selectcolor=color("card"))
#     input_controls.config(bg=color("card"))
#     label_from.config(bg=color("card"), fg=color("text"))
#     label_to.config(bg=color("card"), fg=color("text"))
#     from_menu.config(background=color("card"))
#     to_menu.config(background=color("card"))
#     translate_btn.config(bg=color("accent"), fg="white", activebackground=color("accent_hover"))
#     action_frame.config(bg=color("card"))
#     progress_label.config(bg=color("card"), fg=color("muted"))
#     # right
#     lbl_output.config(bg=color("card"), fg=color("text"))
#     output_text.config(bg="#ffffff" if THEME=="light" else "#0b1320", fg=color("text"), insertbackground=color("text"))
#     out_controls.config(bg=color("card"))
#     # control frame
#     control_frame.config(bg=color("bg"))
#     copy_btn.config(bg=color("card"), fg=color("text"))
#     clear_btn.config(bg=color("card"), fg=color("text"))
#     swap_btn.config(bg=color("card"), fg=color("text"))
#     copy_btn2.config(bg=color("card"), fg=color("text"))
#     pdf_btn.config(bg=color("card"), fg=color("text"))
#     speak_btn.config(bg=color("card"), fg=color("text"))
#     for w in [mode_btn, copy_btn, clear_btn, swap_btn, translate_btn, speak_btn, pdf_btn, copy_btn2]:
#         try:
#             w.config(borderwidth=0)
#         except:
#             pass

# # initial apply
# apply_theme()

# # ----------------------------
# # Keyboard shortcuts & drag-resize polish
# # ----------------------------
# def on_ctrl_enter(event=None):
#     do_translate()
#     return "break"

# root.bind("<Control-Return>", on_ctrl_enter)
# root.bind("<Control-s>", lambda e: export_pdf())

# # ----------------------------
# # Start mainloop
# # ----------------------------
# root.mainloop()


# import pyttsx3

# engine = pyttsx3.init()
# engine.say("Hello! This is a test of pyttsx3.")
# engine.runAndWait()





# """
# main.py - Premium Single-file Language Translator App (Light/Dark, Splash, PDF export, TTS)

# Dependencies:
#     pip install googletrans==4.0.0-rc1 gtts playsound==1.2.2 reportlab

# Run:
#     python main.py
# """

# import base64
# import threading
# import time
# from tkinter import *
# from tkinter import ttk, messagebox, filedialog
# from googletrans import Translator
# from gtts import gTTS
# from playsound import playsound
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# import os

# # ----------------------------
# # Hidden internal language-code storage (encoded)
# # ----------------------------
# _encoded_codes = {
#     "English": "ZW4=",
#     "Hindi": "aGk=",
#     "Urdu": "dXI=",
#     "Arabic": "YXI=",
#     "French": "ZnI=",
#     "German": "ZGU=",
#     "Spanish": "ZXM=",
#     "Italian": "aXQ=",
#     # "Chinese (Simplified)": "enhjbi0=",
#     "Japanese": "amE=",
#     "Korean": "a28="
# }

# def _decode_code(name):
#     b = _encoded_codes.get(name)
#     if not b:
#         return None
#     return base64.b64decode(b).decode("utf-8")

# # ----------------------------
# # App core objects
# # ----------------------------
# translator = Translator()

# # ----------------------------
# # UI / Theme variables
# # ----------------------------
# THEME = "light"  # default

# LIGHT = {
#     "bg": "#eef3fb",
#     "card": "#ffffff",
#     "text": "#1f2937",
#     "muted": "#6b7280",
#     "accent": "#1f6feb",
#     "accent_hover": "#1557c7",
#     "success": "#16a34a",
# }

# DARK = {
#     "bg": "#0b1220",
#     "card": "#0f1724",
#     "text": "#f3f4f6",
#     "muted": "#94a3b8",
#     "accent": "#3b82f6",
#     "accent_hover": "#2563eb",
#     "success": "#22c55e",
# }

# def color(name):
#     return LIGHT[name] if THEME == "light" else DARK[name]

# # ----------------------------
# # Create main window
# # ----------------------------
# root = Tk()
# root.title("🌐 Language Translator")
# root.geometry("980x800")
# root.minsize(880,700)

# # ----------------------------
# # Splash Screen
# # ----------------------------
# def show_splash_then_main():
#     splash = Toplevel(root)
#     splash.overrideredirect(True)
#     splash.geometry("560x280+{}+{}".format(
#         (root.winfo_screenwidth() // 2) - 280,
#         (root.winfo_screenheight() // 2) - 140
#     ))
#     s_canvas = Canvas(splash, width=560, height=280, highlightthickness=0, bg="#0b1220")
#     s_canvas.pack(fill=BOTH, expand=True)
#     title_text = s_canvas.create_text(280, 90, text="Language Translator", fill="#7dd3fc",
#                                       font=("Segoe UI", 30, "bold"))
#     subtitle_text = s_canvas.create_text(280, 140, text="Building your translation — please wait...",
#                                         fill="#94a3b8", font=("Segoe UI", 12))
#     dots = []
#     for i in range(5):
#         dot = s_canvas.create_oval(220 + i*18, 200, 232 + i*18, 212, fill="#60a5fa", outline="")
#         dots.append(dot)
#     splash.update()
#     for _ in range(45):
#         for i, dot in enumerate(dots):
#             s_canvas.move(dot, 0, -6 if (i%2==0) else -3)
#         splash.update()
#         time.sleep(0.02)
#         for i, dot in enumerate(dots):
#             s_canvas.move(dot, 0, 6 if (i%2==0) else 3)
#         splash.update()
#         time.sleep(0.02)
#     splash.destroy()

# root.withdraw()
# t = threading.Thread(target=lambda: (show_splash_then_main(), root.deiconify()), daemon=True)
# t.start()

# # ----------------------------
# # Build main UI layout
# # ----------------------------
# main_frame = Frame(root)
# main_frame.pack(fill=BOTH, expand=True)

# header = Frame(main_frame)
# header.pack(fill=X, padx=22, pady=(14,8))

# title_label = Label(header, text="🌐 Language Translator", font=("Segoe UI", 26, "bold"))
# title_label.pack(side=LEFT, padx=(6,12))
# subtitle_label = Label(header, text="Beautiful UI — Light / Dark • PDF export • TTS • Auto-detect",
#                        font=("Segoe UI", 10))
# subtitle_label.pack(side=LEFT, padx=6, pady=(18,0))

# def toggle_theme():
#     global THEME
#     THEME = "dark" if THEME == "light" else "light"
#     mode_btn.config(text="🌙 Dark Mode" if THEME == "light" else "🌞 Light Mode")
#     apply_theme()

# mode_btn = Button(header, text="🌙 Dark Mode", command=toggle_theme, relief="flat", padx=12, pady=6)
# mode_btn.pack(side=RIGHT, padx=8, pady=6)

# control_frame = Frame(main_frame)
# control_frame.pack(fill=X, padx=22, pady=(0,12))

# def copy_output():
#     txt = output_text.get("1.0", END).strip()
#     if txt:
#         root.clipboard_clear()
#         root.clipboard_append(txt)
#         show_toast("Copied to clipboard")

# def clear_all():
#     input_text.delete("1.0", END)
#     output_text.delete("1.0", END)
#     show_toast("Cleared")

# def swap_languages():
#     a = from_var.get()
#     b = to_var.get()
#     from_var.set(b)
#     to_var.set(a)
#     show_toast("Languages swapped")

# copy_btn = Button(control_frame, text="Copy", command=copy_output, relief="flat", padx=12, pady=6)
# copy_btn.pack(side=RIGHT, padx=6)
# clear_btn = Button(control_frame, text="Clear", command=clear_all, relief="flat", padx=12, pady=6)
# clear_btn.pack(side=RIGHT, padx=6)
# swap_btn = Button(control_frame, text="Swap Languages", command=swap_languages, relief="flat", padx=12, pady=6)
# swap_btn.pack(side=RIGHT, padx=6)

# card = Frame(main_frame, bd=2, relief="groove")
# card.pack(fill=BOTH, expand=True, padx=22, pady=8)

# left_frame = Frame(card)
# left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=18, pady=18)

# lbl_input = Label(left_frame, text="Enter text to translate", font=("Segoe UI", 12, "bold"))
# lbl_input.pack(anchor="w")
# input_text = Text(left_frame, height=15, wrap=WORD, font=("Segoe UI", 11), bd=2, relief="solid")
# input_text.pack(fill=BOTH, expand=True, pady=(6,10))

# detect_var = IntVar()
# detect_check = Checkbutton(left_frame, text="Auto-detect input language", variable=detect_var)
# detect_check.pack(anchor="w")

# input_controls = Frame(left_frame)
# input_controls.pack(fill=X, pady=(8,0))
# label_from = Label(input_controls, text="From:", font=("Segoe UI", 10, "bold"))
# label_from.grid(row=0, column=0, padx=(0,8), pady=2)
# from_var = StringVar()
# from_choices = list(_encoded_codes.keys())
# from_var.set(from_choices[0])
# from_menu = ttk.Combobox(input_controls, textvariable=from_var, values=from_choices, state="readonly", width=24)
# from_menu.grid(row=0, column=1, padx=6)

# label_to = Label(input_controls, text="To:", font=("Segoe UI", 10, "bold"))
# label_to.grid(row=0, column=2, padx=(18,8))
# to_var = StringVar()
# to_choices = list(_encoded_codes.keys())
# to_var.set(to_choices[1])
# to_menu = ttk.Combobox(input_controls, textvariable=to_var, values=to_choices, state="readonly", width=24)
# to_menu.grid(row=0, column=3, padx=6)

# action_frame = Frame(left_frame)
# action_frame.pack(fill=X, pady=(12,6))

# translate_btn = Button(action_frame, text="Translate", padx=18, pady=8, relief="flat")
# translate_btn.pack(side=LEFT)

# progress_label = Label(action_frame, text="", font=("Segoe UI", 10))
# progress_label.pack(side=LEFT, padx=12)

# right_frame = Frame(card, width=420)
# right_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=18, pady=18)

# lbl_output = Label(right_frame, text="Translated output", font=("Segoe UI", 12, "bold"))
# lbl_output.pack(anchor="w")
# output_text = Text(right_frame, height=15, wrap=WORD, font=("Segoe UI", 11), bd=2, relief="solid")
# output_text.pack(fill=BOTH, expand=True, pady=(6,10))

# out_controls = Frame(right_frame)
# out_controls.pack(fill=X, pady=(8,0))

# def speak_output():
#     txt = output_text.get("1.0", END).strip()
#     if not txt:
#         show_toast("Nothing to speak")
#         return
#     try:
#         lang_code = _decode_code(to_var.get())
#         tts = gTTS(text=txt, lang=lang_code)
#         temp_file = "tts_temp.mp3"
#         tts.save(temp_file)
#         playsound(temp_file)
#         os.remove(temp_file)
#     except Exception as e:
#         messagebox.showerror("TTS Error", str(e))

# speak_btn = Button(out_controls, text="🔊 Speak", command=speak_output, relief="flat")
# speak_btn.pack(side=LEFT, padx=6)

# def export_pdf():
#     txt = output_text.get("1.0", END).strip()
#     if not txt:
#         show_toast("Nothing to export")
#         return
#     f = filedialog.asksaveasfilename(defaultextension=".pdf",
#                                      filetypes=[("PDF file","*.pdf")],
#                                      title="Save translation as PDF")
#     if not f: return
#     try:
#         # register Urdu font
#         pdfmetrics.registerFont(TTFont('NotoUrdu', 'NotoNaskhUrdu.ttf'))  # your downloaded font
#         c = canvas.Canvas(f, pagesize=A4)
#         width, height = A4
#         margin = 50
#         text_obj = c.beginText(margin, height - margin)
#         text_obj.setFont("NotoUrdu", 14)
#         lines = txt.splitlines()
#         for line in lines:
#             text_obj.textLine(line)
#         c.drawText(text_obj)
#         c.save()
#         show_toast("PDF saved")
#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to save PDF: {e}")

# pdf_btn = Button(out_controls, text="📄 Export PDF", command=export_pdf, relief="flat")
# pdf_btn.pack(side=LEFT, padx=6)

# copy_btn2 = Button(out_controls, text="Copy", command=copy_output, relief="flat")
# copy_btn2.pack(side=LEFT, padx=6)

# status_bar = Label(root, text="Ready", bd=0, anchor="w", font=("Segoe UI", 9))
# status_bar.pack(fill=X, side=BOTTOM)

# # ----------------------------
# # Helpers
# # ----------------------------
# def _wrap_text(text, width):
#     words = text.split(' ')
#     lines = []
#     cur = ""
#     for w in words:
#         if len(cur) + len(w) + 1 <= width:
#             cur = (cur + " " + w).strip()
#         else:
#             lines.append(cur)
#             cur = w
#     if cur:
#         lines.append(cur)
#     return lines

# def show_toast(msg, timeout=1800):
#     status_bar.config(text=msg)
#     root.after(timeout, lambda: status_bar.config(text="Ready"))

# def _translate_task():
#     text = input_text.get("1.0", END).strip()
#     if not text:
#         show_toast("Enter text to translate")
#         return
#     progress_label.config(text="Translating...")
#     translate_btn.config(state=DISABLED)
#     try:
#         if detect_var.get():
#             detected = translator.detect(text)
#             detected_lang_name = _lang_name_from_code(detected.lang)
#             if detected_lang_name:
#                 from_var.set(detected_lang_name)
#         src_name = from_var.get()
#         dest_name = to_var.get()
#         src_code = _decode_code(src_name)
#         dest_code = _decode_code(dest_name)
#         result = translator.translate(text, src=src_code, dest=dest_code)
#         output_text.delete("1.0", END)
#         output_text.insert(END, result.text)
#         show_toast("Translation complete")
#     except Exception as e:
#         messagebox.showerror("Translation Error", str(e))
#     finally:
#         translate_btn.config(state=NORMAL)
#         progress_label.config(text="")

# def do_translate():
#     threading.Thread(target=_translate_task, daemon=True).start()

# translate_btn.config(command=do_translate)

# def _lang_name_from_code(code):
#     for name, enc in _encoded_codes.items():
#         decoded = base64.b64decode(enc).decode()
#         if decoded.lower() == code.lower():
#             return name
#     return None

# def apply_theme():
#     root.config(bg=color("bg"))
#     title_label.config(bg=color("bg"), fg=color("accent"))
#     subtitle_label.config(bg=color("bg"), fg=color("muted"))
#     mode_btn.config(bg=color("card"), fg=color("text"), activebackground=color("card"))
#     card.config(bg=color("card"))
#     lbl_input.config(bg=color("card"), fg=color("text"))
#     input_text.config(bg="#ffffff" if THEME=="light" else "#0b1320", fg=color("text"), insertbackground=color("text"))
#     detect_check.config(bg=color("card"), fg=color("muted"), selectcolor=color("card"))
#     input_controls.config(bg=color("card"))
#     label_from.config(bg=color("card"), fg=color("text"))
#     label_to.config(bg=color("card"), fg=color("text"))
#     from_menu.config(background=color("card"))
#     to_menu.config(background=color("card"))
#     translate_btn.config(bg=color("accent"), fg="white", activebackground=color("accent_hover"))
#     action_frame.config(bg=color("card"))
#     progress_label.config(bg=color("card"), fg=color("muted"))
#     lbl_output.config(bg=color("card"), fg=color("text"))
#     output_text.config(bg="#ffffff" if THEME=="light" else "#0b1320", fg=color("text"), insertbackground=color("text"))
#     out_controls.config(bg=color("card"))
#     control_frame.config(bg=color("bg"))
#     copy_btn.config(bg=color("card"), fg=color("text"))
#     clear_btn.config(bg=color("card"), fg=color("text"))
#     swap_btn.config(bg=color("card"), fg=color("text"))
#     copy_btn2.config(bg=color("card"), fg=color("text"))
#     pdf_btn.config(bg=color("card"), fg=color("text"))
#     speak_btn.config(bg=color("card"), fg=color("text"))
#     for w in [mode_btn, copy_btn, clear_btn, swap_btn, translate_btn, speak_btn, pdf_btn, copy_btn2]:
#         try:
#             w.config(borderwidth=0)
#         except:
#             pass

# apply_theme()

# # ----------------------------
# # Keyboard shortcuts
# # ----------------------------
# def on_ctrl_enter(event=None):
#     do_translate()
#     return "break"

# root.bind("<Control-Return>", on_ctrl_enter)
# root.bind("<Control-s>", lambda e: export_pdf())

# # ----------------------------
# # Start mainloop
# # ----------------------------
# root.mainloop()




import base64
import threading
import time
from tkinter import *
from tkinter import ttk, messagebox, filedialog
from googletrans import Translator
from gtts import gTTS
from playsound import playsound
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# ----------------------------
# Hidden internal language-code storage (encoded)
# ----------------------------
_encoded_codes = {
    "English": "ZW4=",
    "Hindi": "aGk=",
    "Urdu": "dXI=",
    "Arabic": "YXI=",
    "French": "ZnI=",
    "German": "ZGU=",
    "Spanish": "ZXM=",
    "Italian": "aXQ=",
    "Japanese": "amE=",
    "Korean": "a28="
}

def _decode_code(name):
    b = _encoded_codes.get(name)
    if not b:
        return None
    return base64.b64decode(b).decode("utf-8")

translator = Translator()
THEME = "light"

LIGHT = {"bg":"#eef3fb","card":"#ffffff","text":"#1f2937","muted":"#6b7280","accent":"#1f6feb","accent_hover":"#1557c7","success":"#16a34a"}
DARK = {"bg":"#0b1220","card":"#0f1724","text":"#f3f4f6","muted":"#94a3b8","accent":"#3b82f6","accent_hover":"#2563eb","success":"#22c55e"}
def color(name): return LIGHT[name] if THEME=="light" else DARK[name]

# ----------------------------
root = Tk()
root.title("🌐 Language Translator")
root.geometry("980x800")
root.minsize(880,700)

# ----------------------------
# Splash Screen
def show_splash_then_main():
    splash = Toplevel(root)
    splash.overrideredirect(True)
    splash.geometry(f"560x280+{root.winfo_screenwidth()//2-280}+{root.winfo_screenheight()//2-140}")
    s_canvas = Canvas(splash,width=560,height=280,highlightthickness=0,bg="#0b1220")
    s_canvas.pack(fill=BOTH,expand=True)
    s_canvas.create_text(280,90,text="Language Translator",fill="#7dd3fc",font=("Segoe UI",30,"bold"))
    s_canvas.create_text(280,140,text="Building your translation — please wait...",fill="#94a3b8",font=("Segoe UI",12))
    dots=[]
    for i in range(5):
        dot=s_canvas.create_oval(220+i*18,200,232+i*18,212,fill="#60a5fa",outline="")
        dots.append(dot)
    splash.update()
    for _ in range(45):
        for i,dot in enumerate(dots):
            s_canvas.move(dot,0,-6 if i%2==0 else -3)
        splash.update(); time.sleep(0.02)
        for i,dot in enumerate(dots):
            s_canvas.move(dot,0,6 if i%2==0 else 3)
        splash.update(); time.sleep(0.02)
    splash.destroy()

root.withdraw()
t=threading.Thread(target=lambda:(show_splash_then_main(),root.deiconify()),daemon=True)
t.start()

# ----------------------------
main_frame=Frame(root); main_frame.pack(fill=BOTH,expand=True)
header=Frame(main_frame); header.pack(fill=X,padx=22,pady=(14,8))
title_label=Label(header,text="🌐 Language Translator",font=("Segoe UI",26,"bold")); title_label.pack(side=LEFT,padx=(6,12))
subtitle_label=Label(header,text="Beautiful UI — Light / Dark • PDF export • TTS • Auto-detect",font=("Segoe UI",10)); subtitle_label.pack(side=LEFT,padx=6,pady=(18,0))

def toggle_theme():
    global THEME
    THEME="dark" if THEME=="light" else "light"
    mode_btn.config(text="🌙 Dark Mode" if THEME=="light" else "🌞 Light Mode")
    apply_theme()

mode_btn=Button(header,text="🌙 Dark Mode",command=toggle_theme,relief="flat",padx=12,pady=6); mode_btn.pack(side=RIGHT,padx=8,pady=6)

control_frame=Frame(main_frame); control_frame.pack(fill=X,padx=22,pady=(0,12))

def copy_output():
    txt=output_text.get("1.0",END).strip()
    if txt: root.clipboard_clear(); root.clipboard_append(txt); show_toast("Copied to clipboard")
def clear_all(): input_text.delete("1.0",END); output_text.delete("1.0",END); show_toast("Cleared")
def swap_languages(): a=from_var.get(); b=to_var.get(); from_var.set(b); to_var.set(a); show_toast("Languages swapped")

copy_btn=Button(control_frame,text="Copy",command=copy_output,relief="flat",padx=12,pady=6); copy_btn.pack(side=RIGHT,padx=6)
clear_btn=Button(control_frame,text="Clear",command=clear_all,relief="flat",padx=12,pady=6); clear_btn.pack(side=RIGHT,padx=6)
swap_btn=Button(control_frame,text="Swap Languages",command=swap_languages,relief="flat",padx=12,pady=6); swap_btn.pack(side=RIGHT,padx=6)

card=Frame(main_frame,bd=2,relief="groove"); card.pack(fill=BOTH,expand=True,padx=22,pady=8)
left_frame=Frame(card); left_frame.pack(side=LEFT,fill=BOTH,expand=True,padx=18,pady=18)
lbl_input=Label(left_frame,text="Enter text to translate",font=("Segoe UI",12,"bold")); lbl_input.pack(anchor="w")
input_text=Text(left_frame,height=15,wrap=WORD,font=("Segoe UI",11),bd=2,relief="solid"); input_text.pack(fill=BOTH,expand=True,pady=(6,10))

detect_var=IntVar(); detect_check=Checkbutton(left_frame,text="Auto-detect input language",variable=detect_var); detect_check.pack(anchor="w")

input_controls=Frame(left_frame); input_controls.pack(fill=X,pady=(8,0))
label_from=Label(input_controls,text="From:",font=("Segoe UI",10,"bold")); label_from.grid(row=0,column=0,padx=(0,8),pady=2)
from_var=StringVar(); from_choices=list(_encoded_codes.keys()); from_var.set(from_choices[0])
from_menu=ttk.Combobox(input_controls,textvariable=from_var,values=from_choices,state="readonly",width=24); from_menu.grid(row=0,column=1,padx=6)
label_to=Label(input_controls,text="To:",font=("Segoe UI",10,"bold")); label_to.grid(row=0,column=2,padx=(18,8))
to_var=StringVar(); to_choices=list(_encoded_codes.keys()); to_var.set(to_choices[1])
to_menu=ttk.Combobox(input_controls,textvariable=to_var,values=to_choices,state="readonly",width=24); to_menu.grid(row=0,column=3,padx=6)

action_frame=Frame(left_frame); action_frame.pack(fill=X,pady=(12,6))
translate_btn=Button(action_frame,text="Translate",padx=18,pady=8,relief="flat"); translate_btn.pack(side=LEFT)
progress_label=Label(action_frame,text="",font=("Segoe UI",10)); progress_label.pack(side=LEFT,padx=12)

right_frame=Frame(card,width=420); right_frame.pack(side=LEFT,fill=BOTH,expand=True,padx=18,pady=18)
lbl_output=Label(right_frame,text="Translated output",font=("Segoe UI",12,"bold")); lbl_output.pack(anchor="w")
output_text=Text(right_frame,height=15,wrap=WORD,font=("Segoe UI",11),bd=2,relief="solid"); output_text.pack(fill=BOTH,expand=True,pady=(6,10))
out_controls=Frame(right_frame); out_controls.pack(fill=X,pady=(8,0))

def speak_output():
    txt=output_text.get("1.0",END).strip()
    if not txt: show_toast("Nothing to speak"); return
    try:
        lang_code=_decode_code(to_var.get())
        tts=gTTS(text=txt,lang=lang_code)
        temp_file="tts_temp.mp3"
        tts.save(temp_file)
        playsound(temp_file)
        os.remove(temp_file)
    except Exception as e: messagebox.showerror("TTS Error",str(e))
speak_btn=Button(out_controls,text="🔊 Speak",command=speak_output,relief="flat"); speak_btn.pack(side=LEFT,padx=6)

# ----------------------------
def _wrap_text(text,width):
    words=text.split(' '); lines=[]; cur=""
    for w in words:
        if len(cur)+len(w)+1<=width: cur=(cur+" "+w).strip()
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def show_toast(msg,timeout=1800): status_bar.config(text=msg); root.after(timeout,lambda:status_bar.config(text="Ready"))

def _lang_name_from_code(code):
    for name,enc in _encoded_codes.items():
        decoded=base64.b64decode(enc).decode()
        if decoded.lower()==code.lower(): return name
    return None

def _translate_task():
    text=input_text.get("1.0",END).strip()
    if not text: show_toast("Enter text to translate"); return
    progress_label.config(text="Translating..."); translate_btn.config(state=DISABLED)
    try:
        if detect_var.get():
            detected=translator.detect(text)
            detected_lang_name=_lang_name_from_code(detected.lang)
            if detected_lang_name: from_var.set(detected_lang_name)
        src_name=from_var.get(); dest_name=to_var.get()
        src_code=_decode_code(src_name); dest_code=_decode_code(dest_name)
        result=translator.translate(text,src=src_code,dest=dest_code)
        output_text.delete("1.0",END); output_text.insert(END,result.text); show_toast("Translation complete")
    except Exception as e: messagebox.showerror("Translation Error",str(e))
    finally: translate_btn.config(state=NORMAL); progress_label.config(text="")

def do_translate(): threading.Thread(target=_translate_task,daemon=True).start()
translate_btn.config(command=do_translate)

# ----------------------------
def export_pdf():
    txt=output_text.get("1.0",END).strip()
    if not txt: show_toast("Nothing to export"); return
    f=filedialog.asksaveasfilename(defaultextension=".pdf",
                                   filetypes=[("PDF file","*.pdf")],
                                   title="Save translation as PDF")
    if not f: return
    try:
        font_map={"Urdu":"Noto_Nastaliq_Urdu.ttf","Arabic":"NotoNaskhArabic.ttf",
                  "Hindi":"NotoSansDevanagari-Regular.ttf","Japanese":"NotoSansJP-Regular.otf",
                  "Korean":"NotoSansKR-Regular.otf"}
        target_lang=to_var.get(); font_name="Helvetica"
        if target_lang in font_map:
            font_path=font_map[target_lang]
            if os.path.exists(font_path):
                font_name=target_lang.replace(" ",""); pdfmetrics.registerFont(TTFont(font_name,font_path))
            else:
                messagebox.showwarning("Font Missing",f"Font for {target_lang} ({font_path}) not found. Using default font.")
        c=canvas.Canvas(f,pagesize=A4); width,height=A4; margin=50
        text_obj=c.beginText(margin,height-margin); text_obj.setFont(font_name,14)
        max_chars=90
        for line in txt.splitlines():
            wrapped_lines=_wrap_text(line,max_chars)
            for wline in wrapped_lines: text_obj.textLine(wline)
        c.drawText(text_obj); c.save(); show_toast("PDF saved successfully")
    except Exception as e: messagebox.showerror("Error",f"Failed to save PDF: {e}")

pdf_btn=Button(out_controls,text="📄 Export PDF",command=export_pdf,relief="flat"); pdf_btn.pack(side=LEFT,padx=6)
copy_btn2=Button(out_controls,text="Copy",command=copy_output,relief="flat"); copy_btn2.pack(side=LEFT,padx=6)

status_bar=Label(root,text="Ready",bd=0,anchor="w",font=("Segoe UI",9)); status_bar.pack(fill=X,side=BOTTOM)

# ----------------------------
def apply_theme():
    root.config(bg=color("bg"))
    title_label.config(bg=color("bg"),fg=color("accent"))
    subtitle_label.config(bg=color("bg"),fg=color("muted"))
    mode_btn.config(bg=color("card"),fg=color("text"),activebackground=color("card"))
    card.config(bg=color("card"))
    lbl_input.config(bg=color("card"),fg=color("text"))
    input_text.config(bg="#ffffff" if THEME=="light" else "#0b1320",fg=color("text"),insertbackground=color("text"))
    detect_check.config(bg=color("card"),fg=color("muted"),selectcolor=color("card"))
    input_controls.config(bg=color("card"))
    label_from.config(bg=color("card"),fg=color("text"))
    label_to.config(bg=color("card"),fg=color("text"))
    from_menu.config(background=color("card")); to_menu.config(background=color("card"))
    translate_btn.config(bg=color("accent"),fg="white",activebackground=color("accent_hover"))
    action_frame.config(bg=color("card")); progress_label.config(bg=color("card"),fg=color("muted"))
    lbl_output.config(bg=color("card"),fg=color("text"))
    output_text.config(bg="#ffffff" if THEME=="light" else "#0b1320",fg=color("text"),insertbackground=color("text"))
    out_controls.config(bg=color("card")); control_frame.config(bg=color("bg"))
    copy_btn.config(bg=color("card"),fg=color("text")); clear_btn.config(bg=color("card"),fg=color("text"))
    swap_btn.config(bg=color("card"),fg=color("text")); copy_btn2.config(bg=color("card"),fg=color("text"))
    pdf_btn.config(bg=color("card"),fg=color("text")); speak_btn.config(bg=color("card"),fg=color("text"))
    for w in [mode_btn,copy_btn,clear_btn,swap_btn,translate_btn,speak_btn,pdf_btn,copy_btn2]:
        try: w.config(borderwidth=0)
        except: pass

apply_theme()
def on_ctrl_enter(event=None): do_translate(); return "break"
root.bind("<Control-Return>",on_ctrl_enter)
root.bind("<Control-s>",lambda e: export_pdf())
root.mainloop()


# import base64
# import threading
# import time
# from tkinter import *
# from tkinter import ttk, messagebox, filedialog
# from googletrans import Translator
# from gtts import gTTS
# from playsound import playsound
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# import os
# import requests  # Added for font downloads

# try:
#     import arabic_reshaper
#     from bidi.algorithm import get_display
# except ImportError:
#     messagebox.showerror("Missing Modules", "Please install arabic-reshaper and python-bidi: pip install arabic-reshaper python-bidi")
#     # You can exit or continue without RTL support

# # ----------------------------
# # Hidden internal language-code storage (encoded)
# # ----------------------------
# _encoded_codes = {
#     "English": "ZW4=",
#     "Hindi": "aGk=",
#     "Urdu": "dXI=",
#     "Arabic": "YXI=",
#     "French": "ZnI=",
#     "German": "ZGU=",
#     "Spanish": "ZXM=",
#     "Italian": "aXQ=",
#     "Japanese": "amE=",
#     "Korean": "a28="
# }

# def _decode_code(name):
#     b = _encoded_codes.get(name)
#     if not b:
#         return None
#     return base64.b64decode(b).decode("utf-8")

# translator = Translator()
# THEME = "light"

# LIGHT = {"bg":"#eef3fb","card":"#ffffff","text":"#1f2937","muted":"#6b7280","accent":"#1f6feb","accent_hover":"#1557c7","success":"#16a34a"}
# DARK = {"bg":"#0b1220","card":"#0f1724","text":"#f3f4f6","muted":"#94a3b8","accent":"#3b82f6","accent_hover":"#2563eb","success":"#22c55e"}
# def color(name): return LIGHT[name] if THEME=="light" else DARK[name]

# # ----------------------------
# root = Tk()
# root.title("🌐 Language Translator")
# root.geometry("980x800")
# root.minsize(880,700)

# # ----------------------------
# # Splash Screen
# def show_splash_then_main():
#     splash = Toplevel(root)
#     splash.overrideredirect(True)
#     splash.geometry(f"560x280+{root.winfo_screenwidth()//2-280}+{root.winfo_screenheight()//2-140}")
#     s_canvas = Canvas(splash,width=560,height=280,highlightthickness=0,bg="#0b1220")
#     s_canvas.pack(fill=BOTH,expand=True)
#     s_canvas.create_text(280,90,text="Language Translator",fill="#7dd3fc",font=("Segoe UI",30,"bold"))
#     s_canvas.create_text(280,140,text="Building your translation — please wait...",fill="#94a3b8",font=("Segoe UI",12))
#     dots=[]
#     for i in range(5):
#         dot=s_canvas.create_oval(220+i*18,200,232+i*18,212,fill="#60a5fa",outline="")
#         dots.append(dot)
#     splash.update()
#     for _ in range(45):
#         for i,dot in enumerate(dots):
#             s_canvas.move(dot,0,-6 if i%2==0 else -3)
#         splash.update(); time.sleep(0.02)
#         for i,dot in enumerate(dots):
#             s_canvas.move(dot,0,6 if i%2==0 else 3)
#         splash.update(); time.sleep(0.02)
#     splash.destroy()

# root.withdraw()
# t=threading.Thread(target=lambda:(show_splash_then_main(),root.deiconify()),daemon=True)
# t.start()

# # ----------------------------
# main_frame=Frame(root); main_frame.pack(fill=BOTH,expand=True)
# header=Frame(main_frame); header.pack(fill=X,padx=22,pady=(14,8))
# title_label=Label(header,text="🌐 Language Translator",font=("Segoe UI",26,"bold")); title_label.pack(side=LEFT,padx=(6,12))
# subtitle_label=Label(header,text="Beautiful UI — Light / Dark • PDF export • TTS • Auto-detect",font=("Segoe UI",10)); subtitle_label.pack(side=LEFT,padx=6,pady=(18,0))

# def toggle_theme():
#     global THEME
#     THEME="dark" if THEME=="light" else "light"
#     mode_btn.config(text="🌙 Dark Mode" if THEME=="light" else "🌞 Light Mode")
#     apply_theme()

# mode_btn=Button(header,text="🌙 Dark Mode",command=toggle_theme,relief="flat",padx=12,pady=6); mode_btn.pack(side=RIGHT,padx=8,pady=6)

# control_frame=Frame(main_frame); control_frame.pack(fill=X,padx=22,pady=(0,12))

# def copy_output():
#     txt=output_text.get("1.0",END).strip()
#     if txt: root.clipboard_clear(); root.clipboard_append(txt); show_toast("Copied to clipboard")
# def clear_all(): input_text.delete("1.0",END); output_text.delete("1.0",END); show_toast("Cleared")
# def swap_languages(): a=from_var.get(); b=to_var.get(); from_var.set(b); to_var.set(a); show_toast("Languages swapped")

# copy_btn=Button(control_frame,text="Copy",command=copy_output,relief="flat",padx=12,pady=6); copy_btn.pack(side=RIGHT,padx=6)
# clear_btn=Button(control_frame,text="Clear",command=clear_all,relief="flat",padx=12,pady=6); clear_btn.pack(side=RIGHT,padx=6)
# swap_btn=Button(control_frame,text="Swap Languages",command=swap_languages,relief="flat",padx=12,pady=6); swap_btn.pack(side=RIGHT,padx=6)

# card=Frame(main_frame,bd=2,relief="groove"); card.pack(fill=BOTH,expand=True,padx=22,pady=8)
# left_frame=Frame(card); left_frame.pack(side=LEFT,fill=BOTH,expand=True,padx=18,pady=18)
# lbl_input=Label(left_frame,text="Enter text to translate",font=("Segoe UI",12,"bold")); lbl_input.pack(anchor="w")
# input_text=Text(left_frame,height=15,wrap=WORD,font=("Segoe UI",11),bd=2,relief="solid"); input_text.pack(fill=BOTH,expand=True,pady=(6,10))

# detect_var=IntVar(); detect_check=Checkbutton(left_frame,text="Auto-detect input language",variable=detect_var); detect_check.pack(anchor="w")

# input_controls=Frame(left_frame); input_controls.pack(fill=X,pady=(8,0))
# label_from=Label(input_controls,text="From:",font=("Segoe UI",10,"bold")); label_from.grid(row=0,column=0,padx=(0,8),pady=2)
# from_var=StringVar(); from_choices=list(_encoded_codes.keys()); from_var.set(from_choices[0])
# from_menu=ttk.Combobox(input_controls,textvariable=from_var,values=from_choices,state="readonly",width=24); from_menu.grid(row=0,column=1,padx=6)
# label_to=Label(input_controls,text="To:",font=("Segoe UI",10,"bold")); label_to.grid(row=0,column=2,padx=(18,8))
# to_var=StringVar(); to_choices=list(_encoded_codes.keys()); to_var.set(to_choices[1])
# to_menu=ttk.Combobox(input_controls,textvariable=to_var,values=to_choices,state="readonly",width=24); to_menu.grid(row=0,column=3,padx=6)

# action_frame=Frame(left_frame); action_frame.pack(fill=X,pady=(12,6))
# translate_btn=Button(action_frame,text="Translate",padx=18,pady=8,relief="flat"); translate_btn.pack(side=LEFT)
# progress_label=Label(action_frame,text="",font=("Segoe UI",10)); progress_label.pack(side=LEFT,padx=12)

# right_frame=Frame(card,width=420); right_frame.pack(side=LEFT,fill=BOTH,expand=True,padx=18,pady=18)
# lbl_output=Label(right_frame,text="Translated output",font=("Segoe UI",12,"bold")); lbl_output.pack(anchor="w")
# output_text=Text(right_frame,height=15,wrap=WORD,font=("Segoe UI",11),bd=2,relief="solid"); output_text.pack(fill=BOTH,expand=True,pady=(6,10))
# out_controls=Frame(right_frame); out_controls.pack(fill=X,pady=(8,0))

# def speak_output():
#     txt=output_text.get("1.0",END).strip()
#     if not txt: show_toast("Nothing to speak"); return
#     try:
#         lang_code=_decode_code(to_var.get())
#         tts=gTTS(text=txt,lang=lang_code)
#         temp_file="tts_temp.mp3"
#         tts.save(temp_file)
#         playsound(temp_file)
#         os.remove(temp_file)
#     except Exception as e: messagebox.showerror("TTS Error",str(e))
# speak_btn=Button(out_controls,text="🔊 Speak",command=speak_output,relief="flat"); speak_btn.pack(side=LEFT,padx=6)

# # ----------------------------
# def _wrap_text(text, c, font_name, font_size, max_width):
#     lines = []
#     words = text.split()
#     cur = ""
#     for w in words:
#         test = cur + (" " if cur else "") + w
#         w_width = pdfmetrics.stringWidth(test, font_name, font_size)
#         if w_width <= max_width:
#             cur = test
#         else:
#             if cur:
#                 lines.append(cur)
#             cur = w
#     if cur:
#         lines.append(cur)
#     return lines

# def show_toast(msg,timeout=1800): status_bar.config(text=msg); root.after(timeout,lambda:status_bar.config(text="Ready"))

# def _lang_name_from_code(code):
#     for name,enc in _encoded_codes.items():
#         decoded=base64.b64decode(enc).decode()
#         if decoded.lower()==code.lower(): return name
#     return None

# def _translate_task():
#     text=input_text.get("1.0",END).strip()
#     if not text: show_toast("Enter text to translate"); return
#     progress_label.config(text="Translating..."); translate_btn.config(state=DISABLED)
#     try:
#         if detect_var.get():
#             detected=translator.detect(text)
#             detected_lang_name=_lang_name_from_code(detected.lang)
#             if detected_lang_name: from_var.set(detected_lang_name)
#         src_name=from_var.get(); dest_name=to_var.get()
#         src_code=_decode_code(src_name); dest_code=_decode_code(dest_name)
#         result=translator.translate(text,src=src_code,dest=dest_code)
#         output_text.delete("1.0",END); output_text.insert(END,result.text); show_toast("Translation complete")
#     except Exception as e: messagebox.showerror("Translation Error",str(e))
#     finally: translate_btn.config(state=NORMAL); progress_label.config(text="")

# def do_translate(): threading.Thread(target=_translate_task,daemon=True).start()
# translate_btn.config(command=do_translate)

# # ----------------------------
# def export_pdf():
#     txt=output_text.get("1.0",END).strip()
#     if not txt: show_toast("Nothing to export"); return
#     f=filedialog.asksaveasfilename(defaultextension=".pdf",
#                                    filetypes=[("PDF file","*.pdf")],
#                                    title="Save translation as PDF")
#     if not f: return
#     try:
#         font_map={"Urdu":"NotoNastaliqUrdu-Regular.ttf","Arabic":"NotoNaskhArabic-Regular.ttf",
#                   "Hindi":"NotoSansDevanagari-Regular.ttf","Japanese":"NotoSansJP-Regular.otf",
#                   "Korean":"NotoSansKR-Regular.otf"}
#         font_urls={"NotoNastaliqUrdu-Regular.ttf":"https://raw.githubusercontent.com/notofonts/noto-fonts/main/hinted/ttf/NotoNastaliqUrdu/NotoNastaliqUrdu-Regular.ttf",
#                    "NotoNaskhArabic-Regular.ttf":"https://raw.githubusercontent.com/notofonts/noto-fonts/main/hinted/ttf/NotoNaskhArabic/NotoNaskhArabic-Regular.ttf",
#                    "NotoSansDevanagari-Regular.ttf":"https://raw.githubusercontent.com/notofonts/noto-fonts/main/hinted/ttf/NotoSansDevanagari/NotoSansDevanagari-Regular.ttf",
#                    "NotoSansJP-Regular.otf":"https://raw.githubusercontent.com/googlefonts/noto-cjk/main/Sans/OTF/Japanese/NotoSansJP-Regular.otf",
#                    "NotoSansKR-Regular.otf":"https://raw.githubusercontent.com/googlefonts/noto-cjk/main/Sans/OTF/Korean/NotoSansKR-Regular.otf"}
#         target_lang=to_var.get(); font_name="Helvetica"; font_path = font_map.get(target_lang)
#         is_rtl = target_lang in ["Urdu", "Arabic"]
#         if is_rtl:
#             try:
#                 arabic_reshaper.reshape
#                 get_display
#             except NameError:
#                 raise ImportError("arabic_reshaper and python-bidi are required for RTL languages like Urdu/Arabic.")
#         if font_path:
#             if not os.path.exists(font_path):
#                 url = font_urls.get(font_path)
#                 if url:
#                     response = requests.get(url, timeout=10)
#                     response.raise_for_status()
#                     with open(font_path, 'wb') as font_file:
#                         font_file.write(response.content)
#                     show_toast(f"Downloaded font: {font_path}")
#                 else:
#                     raise ValueError(f"No download URL for font: {font_path}")
#             if os.path.exists(font_path):
#                 font_name=target_lang.replace(" ","")
#                 pdfmetrics.registerFont(TTFont(font_name, font_path))
#             else:
#                 messagebox.showwarning("Font Missing",f"Font for {target_lang} ({font_path}) not found. Using default font.")
#         c=canvas.Canvas(f,pagesize=A4); width,height=A4; margin=50
#         max_text_width = width - 2 * margin
#         font_size = 14
#         line_height = 18
#         y = height - margin - font_size
#         c.setFont(font_name, font_size)
#         for para in txt.splitlines():
#             wrapped_lines = _wrap_text(para, c, font_name, font_size, max_text_width)
#             for line in wrapped_lines:
#                 display_text = line
#                 if is_rtl:
#                     reshaped = arabic_reshaper.reshape(line)
#                     display_text = get_display(reshaped)
#                 str_width = pdfmetrics.stringWidth(display_text, font_name, font_size)
#                 x = margin if not is_rtl else (width - margin - str_width)
#                 c.drawString(x, y, display_text)
#                 y -= line_height
#             y -= 6  # Extra space between paragraphs
#         c.save(); show_toast("PDF saved successfully")
#     except Exception as e: messagebox.showerror("Error",f"Failed to save PDF: {e}")

# pdf_btn=Button(out_controls,text="📄 Export PDF",command=export_pdf,relief="flat"); pdf_btn.pack(side=LEFT,padx=6)
# copy_btn2=Button(out_controls,text="Copy",command=copy_output,relief="flat"); copy_btn2.pack(side=LEFT,padx=6)

# status_bar=Label(root,text="Ready",bd=0,anchor="w",font=("Segoe UI",9)); status_bar.pack(fill=X,side=BOTTOM)

# # ----------------------------
# def apply_theme():
#     root.config(bg=color("bg"))
#     title_label.config(bg=color("bg"),fg=color("accent"))
#     subtitle_label.config(bg=color("bg"),fg=color("muted"))
#     mode_btn.config(bg=color("card"),fg=color("text"),activebackground=color("card"))
#     card.config(bg=color("card"))
#     lbl_input.config(bg=color("card"),fg=color("text"))
#     input_text.config(bg="#ffffff" if THEME=="light" else "#0b1320",fg=color("text"),insertbackground=color("text"))
#     detect_check.config(bg=color("card"),fg=color("muted"),selectcolor=color("card"))
#     input_controls.config(bg=color("card"))
#     label_from.config(bg=color("card"),fg=color("text"))
#     label_to.config(bg=color("card"),fg=color("text"))
#     from_menu.config(background=color("card")); to_menu.config(background=color("card"))
#     translate_btn.config(bg=color("accent"),fg="white",activebackground=color("accent_hover"))
#     action_frame.config(bg=color("card")); progress_label.config(bg=color("card"),fg=color("muted"))
#     lbl_output.config(bg=color("card"),fg=color("text"))
#     output_text.config(bg="#ffffff" if THEME=="light" else "#0b1320",fg=color("text"),insertbackground=color("text"))
#     out_controls.config(bg=color("card")); control_frame.config(bg=color("bg"))
#     copy_btn.config(bg=color("card"),fg=color("text")); clear_btn.config(bg=color("card"),fg=color("text"))
#     swap_btn.config(bg=color("card"),fg=color("text")); copy_btn2.config(bg=color("card"),fg=color("text"))
#     pdf_btn.config(bg=color("card"),fg=color("text")); speak_btn.config(bg=color("card"),fg=color("text"))
#     for w in [mode_btn,copy_btn,clear_btn,swap_btn,translate_btn,speak_btn,pdf_btn,copy_btn2]:
#         try: w.config(borderwidth=0)
#         except: pass

# apply_theme()
# def on_ctrl_enter(event=None): do_translate(); return "break"
# root.bind("<Control-Return>",on_ctrl_enter)
# root.bind("<Control-s>",lambda e: export_pdf())
# root.mainloop()