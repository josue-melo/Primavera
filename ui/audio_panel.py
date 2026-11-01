import customtkinter as ctk
from tkinter import filedialog
from os.path import basename
from backend.transcriber import transcribe

COLORS = {
    "primary": "#477A58",
    "background": "#F3EEDC",
    "accent": "#E6B95C",
    "secondary": "#D995A5",
    "text": "#293B30",
    "surface": "#DCE6D8",
    "white": "#FFFFFF",
}

LANGUAGES = {
    "Português": "pt",
    "Inglês": "en",
    "Espanhol": "es",
    "Francês": "fr",
    "Alemão": "de"
}

class AudioPanel(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            fg_color=COLORS["surface"],
            corner_radius=12
        )

        self.file_path = None

        self.grid_columnconfigure(0, weight=1)

        # Título
        self.title = ctk.CTkLabel(
            self,
            text="Arquivo de áudio",
            font=("Arial", 16, "bold"),
            text_color=COLORS["text"]
        )

        self.title.grid(
            row=0, column=0,
            padx=15, pady=(15, 5),
            sticky="w"
        )

        # Nome do arquivo
        self.file_label = ctk.CTkLabel(
            self,
            text="Nenhum arquivo selecionado",
            text_color=COLORS["text"]
        )

        self.file_label.grid(
            row=1, column=0,
            padx=15, pady=10,
            sticky="w"
        )

        # Seleção de arquivo
        self.select_button = ctk.CTkButton(
            self,
            text="Selecionar áudio",
            fg_color=COLORS["primary"],
            hover_color="#365F44",
            command=self.select_audio
        )

        self.select_button.grid(
            row=1, column=1,
            padx=15, pady=10
        )

        # Idioma
        self.language_label = ctk.CTkLabel(
            self,
            text="Idioma do áudio:",
            text_color=COLORS["text"]
        )

        self.language_label.grid(
            row=2, column=0,
            padx=15, pady=5,
            sticky="w"
        )

        self.language_menu = ctk.CTkOptionMenu(
            self,
            values=[
                "Português",
                "Inglês",
                "Espanhol",
                "Francês",
                "Alemão"
            ],
            fg_color=COLORS["primary"],
            button_color="#365F44",
            button_hover_color="#293B30"
        )

        self.language_menu.grid(
            row=3, column=0,
            padx=15, pady=(0, 15),
            sticky="w"
        )

        # Botão de transcrição
        self.transcribe_button = ctk.CTkButton(
            self,
            text="Transcrever áudio",
            fg_color=COLORS["primary"],
            hover_color="#365F44",
            command=self.transcribe
        )

        self.transcribe_button.grid(
            row=3, column=1,
            padx=15, pady=(0, 15)
        )

    def select_audio(self):

        path = filedialog.askopenfilename(
            title="Selecionar áudio",
            filetypes=[
                ("Arquivos de áudio", "*.mp3 *.wav *.ogg *.m4a *.flac"),
                ("Todos os arquivos", "*.*")
            ]
        )

        if path:
            self.file_path = path

            self.file_label.configure(
                text=basename(path)
            )

    def transcribe(self):

        if not self.file_path:
            print("Selecione um arquivo primeiro!")
            return

        language_name = self.language_menu.get()
        language_code = LANGUAGES[language_name]

        text = transcribe(
            path=self.file_path,
            language=language_code
        )

        self.master.text_panel.textbox.delete("1.0", "end")
        self.master.text_panel.textbox.insert("1.0", text)