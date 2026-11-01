import customtkinter as ctk
from tkinter import filedialog

COLORS = {
    "primary": "#477A58",
    "background": "#F3EEDC",
    "accent": "#E6B95C",
    "secondary": "#D995A5",
    "text": "#293B30",
    "surface": "#DCE6D8",
    "white": "#FFFFFF",
}

class TextPanel(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            fg_color="transparent"
        )

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.title = ctk.CTkLabel(
            self,
            text="Transcrição",
            font=("Arial", 18, "bold"),
            text_color=COLORS["text"]
        )

        self.title.grid(
            row=0, column=0,
            pady=(10, 8),
            sticky="w"
        )

        self.textbox = ctk.CTkTextbox(
            self,
            fg_color=COLORS["white"],
            text_color=COLORS["text"],
            border_color=COLORS["surface"],
            border_width=2,
            corner_radius=10,
            font=("Arial", 14),
            wrap="word"
        )

        self.textbox.grid(
            row=1, column=0,
            sticky="nsew"
        )

        self.toolbar = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.toolbar.grid(
            row=2, column=0,
            pady=12,
            sticky="e"
        )

        self.copy_button = ctk.CTkButton(
            self.toolbar,
            text="Copiar",
            fg_color=COLORS["surface"],
            text_color=COLORS["text"],
            hover_color="#C4D4C0",
            command=self.copy_text
        )

        self.copy_button.pack(
            side="left",
            padx=5
        )

        self.save_button = ctk.CTkButton(
            self.toolbar,
            text="Salvar",
            fg_color=COLORS["primary"],
            hover_color="#365F44",
            command=self.save_text
        )

        self.save_button.pack(
            side="left",
            padx=5
        )

    def copy_text(self):

        content = self.textbox.get("1.0", "end-1c")

        if content:
            root = self.winfo_toplevel()

            root.clipboard_clear()
            root.clipboard_append(content)
            root.update()

    def save_text(self):

        content = self.textbox.get("1.0", "end-1c")

        if not content.strip():
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Arquivo de texto", "*.txt")
            ]
        )

        if path:
            with open(path, "w", encoding="utf-8") as file:
                file.write(content)