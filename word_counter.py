import tkinter as tk
import re
import string
window = tk.Tk()
window.title("WORD COUNTER")

def countWords():
    input_text = str(text.get("1.0", "end-1c")).strip()

    all_punctuation = string.punctuation
    punct = f"[\n {re.escape(all_punctuation)}]+"

    list_words = re.split(punct, input_text)
    count_words = len(list_words)
    result_lbl["text"] = f"There are {count_words} words in the above text!"
    print(list_words)


#define frame
window.rowconfigure(0, weight=8)
window.rowconfigure((1,2), weight=1)
window.columnconfigure(0, weight=1)

#INPUT TEXT
text = tk.Text(window)
text.grid(row=0, column=0, padx=10, pady=10, sticky="news")

#LABEL
result_lbl = tk.Label(window, text="Write or Paste in your message, then click on the Button to count")
result_lbl.grid(row=1, column=0, padx=5, sticky="news")

#BUTTONS
frame = tk.Frame(window)
frame.grid(row=2, column=0, sticky="news")

quit_button = tk.Button(frame, text="Quit", foreground="white", background="red", relief="ridge", command = window.quit())
quit_button.pack(side="right", padx=5, pady=5)

count_button = tk.Button(frame, text="Get Count", foreground="white", background="blue", relief="ridge", command = countWords)
count_button.pack(side="right", padx=5, pady=5)

window.mainloop()

