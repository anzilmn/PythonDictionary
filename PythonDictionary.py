import tkinter as tk
from tkinter import *
import tkinter.scrolledtext as scrolledtext
from PyDictionary import PyDictionary

def find_meaning():
    try:
        word = input_word.get()
        meaning_details = "\n\n".join([f"{pos.capitalize()}:\n" + "\n".join([f"- {meaning}" for meaning in meanings]) for pos, meanings in PyDictionary().meaning(word).items()]) if PyDictionary().meaning(word) else "Meaning not found."
        update_display(meaning_details)
    except Exception as e:
        update_display(f"Error occurred: {str(e)}")

def update_display(text):
    meaning_details.config(state=NORMAL)
    meaning_details.delete('1.0', END)
    meaning_details.insert(END, text)
    meaning_details.config(state=DISABLED)

root = tk.Tk()
root.title("PythonDictionary")
root.geometry("442x460")
root.config(background="black")
root.resizable(False, False)

input_word = StringVar()

Label(root, text="WORD : ", bg="white").grid(row=0, column=0, padx=10, pady=5)
Entry(root, width=25, bg='white', textvariable=input_word).grid(row=0, column=1, padx=10, pady=5)
Button(root, text="SEARCH", bg="white", command=find_meaning).grid(row=0, column=2, padx=10, pady=5)
Label(root, text="MEANING : ", bg="white").grid(row=1, column=0, padx=10, pady=5)

meaning_details = scrolledtext.ScrolledText(root, width=40, height=20, bg='white')
meaning_details.grid(row=2, column=0, rowspan=10, columnspan=3, padx=10, pady=5)
meaning_details.config(state=DISABLED, font="Calibri 12", wrap="word")

root.mainloop()
