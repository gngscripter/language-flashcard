
import tkinter as tk                               
from tkinter import ttk, messagebox                 
from googletrans import Translator              
from gtts import gTTS                                    
import os                                           

class LanguageFlashcards:
    def __init__(self, master):
        self.master = master
        self.master.title("LANGUAGE FLASHCARD")

        self.languages = {
            'auto': 'Auto Detect',
            'en': 'English',
            'fr': 'French',
            'es': 'Spanish',
            'de': 'German',
            'it': 'Italian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh-cn': 'Chinese (Simplified)',
            'zh-tw': 'Chinese (Traditional)'
        }

        self.source_language_var = tk.StringVar()
        self.target_language_var = tk.StringVar()

        self.create_language_selection_frame()

    def create_language_selection_frame(self):
        self.language_selection_frame = tk.Frame(self.master)
        self.language_selection_frame.pack()

        self.source_language_label = tk.Label(self.language_selection_frame, text="Select your language:")
        self.source_language_label.grid(row=0, column=0, padx=5, pady=5)

        self.source_language_combobox = ttk.Combobox(self.language_selection_frame, textvariable=self.source_language_var, values=list(self.languages.values())) 
        self.source_language_combobox.grid(row=0, column=1, padx=5, pady=5)

        self.target_language_label = tk.Label(self.language_selection_frame, text="Select flashcard language:")
        self.target_language_label.grid(row=1, column=0, padx=5, pady=5)

        self.target_language_combo = ttk.Combobox(self.language_selection_frame, textvariable=self.target_language_var, values=list(self.languages.values())) 
        self.target_language_combo.grid(row=1, column=1, padx=5, pady=5)

        self.translate_button = tk.Button(self.language_selection_frame, text="Start Flashcards", command=self.start_flashcards)
        self.translate_button.grid(row=2, columnspan=2, padx=5, pady=5)

    def start_flashcards(self):
        source_language = self.get_language_code(self.source_language_var.get())
        target_language = self.get_language_code(self.target_language_var.get())

        if not source_language or not target_language:
            messagebox.showwarning("Warning", "PLEASE SELECT LANGUAGES ")
            return

        self.language_selection_frame.destroy()  # Destroy the language selection frame

        self.create_flashcards_frame(source_language, target_language)

    def create_flashcards_frame(self, source_language, target_language):
        self.flashcards_frame = tk.Frame(self.master)
        self.flashcards_frame.pack()

        self.label = tk.Label(self.flashcards_frame, text=f"ENTER WORD OR PHRASE IN {self.languages[source_language]}:")
        self.label.grid(row=0, column=0, padx=5, pady=5)

        self.entry = tk.Entry(self.flashcards_frame) 
        self.entry.grid(row=0, column=1, padx=5, pady=5)

        self.translate_button = tk.Button(self.flashcards_frame, text="Translate", command=lambda: self.translate(source_language, target_language))
        self.translate_button.grid(row=1, column=0, padx=5, pady=5)

        self.voice_button = tk.Button(self.flashcards_frame, text="Voice", command=lambda: self.play_voice())
        self.voice_button.grid(row=1, column=1, padx=5, pady=5)  # Placed beside the entry widget



    def translate(self, source_language, target_language):
        text = self.entry.get()
        translator = Translator()
        translated_text = translator.translate(text, src=source_language, dest=target_language).text
        translated_message = f"Translated text: {translated_text}"
        messagebox.showinfo("Translation", translated_message)
        # Play voice when OK button in translation messagebox is clicked
        self.play_voice(translated_text)



    

    def play_voice(self, text=None):
        if text is None:
            text = self.entry.get()
        tts = gTTS(text=text, lang='en')
        tts.save("translated_voice.mp3")
        os.system("afplay translated_voice.mp3")  # for macOS

    def get_language_code(self, language_name):
        for code, name in self.languages.items():
            if name == language_name:
                return code
        return None

def main():
    WINDOW = tk.Tk()
    app = LanguageFlashcards(WINDOW)
    WINDOW.mainloop()

if __name__ == "__main__":
    main()