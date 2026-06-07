import tkinter as tk
from tkinter import ttk
from googletrans import Translator
import pyperclip
from gtts import gTTS
from playsound import playsound 
import os
from tkinter import messagebox

root = tk.Tk()

root.title("AI-Powered Language Translation Tool")
root.geometry("600x600")

# Heading
title = tk.Label(
    root,
    text= "AI-Powered Language Translation Tool",
    font =("Arial",16 ,"bold")
)
title.pack(pady=10)

#Input Label
label = tk.Label(
    root,
    text="Enter text"
)
label.pack()

#Text Box
input_box = tk.Text(
    root,
    height = 5,
    width =40
)
input_box.pack(pady=10)

#Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Korean": "ko"
}
# Source language
source_lang = ttk.Combobox(
    root,
    values =list(languages.keys()),
    state ="readonly"
)
source_lang.set("English")
source_lang.pack(pady=5)

#Target Language
target_lang = ttk.Combobox(
    root,
    values =list(languages.keys()),
    state="readonly"
)
target_lang.set("Hindi")
target_lang.pack(pady=5)

#Translate function
def translate_text():

    text = input_box.get("1.0", tk.END).strip()


    if text == "":
     messagebox.showwarning(
        "Warning",
        "please enter text"
     )
     return
    
    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    translator = Translator()

    translated = translator.translate(
        text,
        src=source,
        dest=target
    )

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, translated.text)

#Translate Button
translate_btn = tk.Button(
    root,
    text = "Translate",
    command = translate_text,
    bg = "green",
    fg = "white"
)
translate_btn.pack(pady=10)

#Output Label
output_label = tk.Label(
    root,
    text="Translated Text"
)
output_label.pack()

#Output Box
output_box = tk.Text(
    root,
    height=5,
    width=40
)
output_box.pack(pady=10)
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# copy text
def copy_text():
    text = output_box.get(
        "1.0",
        tk.END
    )
    pyperclip.copy(text)

# copy button
copy_btn = tk.Button(
    button_frame,
    text="Copy",
    command=copy_text
)
copy_btn.pack(side = "left" ,padx = 5,pady=5)

# speak text
def speak_text():
    text = output_box.get(
        "1.0",
        tk.END
    ).strip()
    if text:
        tts = gTTS(text = text)
        tts.save("voice.mp3")
        playsound("voice.mp3")
        os.remove("voice.mp3")

# speak button
speak_btn = tk.Button(
    button_frame,
    text = "Speak",
    command=speak_text
)
speak_btn.pack(side = "left" ,padx = 5,pady=5)

def clear_text():
    input_box.delete("1.0",tk.END)
    output_box.delete("1.0",tk.END)

clear_btn = tk.Button(
    button_frame,
    text ="Clear",
    command=clear_text

)

clear_btn.pack(side = "left" ,padx = 5,pady=5)

#Swap language
def swap_languages():
    source = source_lang.get()
    target = target_lang.get()

    source_lang.set(target)
    target_lang.set(source)

swap_btn = tk.Button(
    button_frame,
    text= "Swap",
    command = swap_languages
)
swap_btn.pack(side = "left" ,padx = 5,pady=5)




root.mainloop()