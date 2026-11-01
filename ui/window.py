import customtkinter as ctk
from ui.audio_panel import AudioPanel
from ui.text_panel import TextPanel

COLORS = {
    "primary": "#477A58",
    "background": "#F3EEDC",
    "accent": "#E6B95C",
    "secondary": "#D995A5",
    "text": "#293B30",
    "surface": "#DCE6D8",
    "white": "#FFFFFF",
}

class PrimaveraWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Primavera")
        self.geometry("900x650")
        self.minsize(700, 500)

        self.configure(
            fg_color=COLORS["background"]
        )

        # Configuração do layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.create_header()

        self.audio_panel = AudioPanel(self)

        self.audio_panel.grid(
            row=1,
            column=0,
            padx=25,
            pady=10,
            sticky="ew"
        )

        self.text_panel = TextPanel(self)

        self.text_panel.grid(
            row=2,
            column=0,
            padx=25,
            pady=10,
            sticky="nsew"
        )

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        header.grid(
            row=0,
            column=0,
            padx=25,
            pady=(20, 15),
            sticky="ew"
        )

        title = ctk.CTkLabel(
            header,
            text="Primavera",
            font=("Arial", 28, "bold"),
            text_color=COLORS["text"]
        )

        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header,
            text="Seu espaço de transcrição de áudio",
            font=("Arial", 13),
            text_color=COLORS["primary"]
        )

        subtitle.pack(anchor="w")