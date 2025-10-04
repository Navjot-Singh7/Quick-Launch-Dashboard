from tkinter import *
from tkinter import ttk
import webbrowser
from PIL import ImageTk, Image

def open_websites():
	google = "https://www.google.com/"
	youtube = "https://m.youtube.com/"
	wikipedia = "https://www.wikipedia.org/"
	amazon = "https://www.amazon.com/"
	github = "https://github.com/"
	
	if engine.get() == "Google":
		webbrowser.open(google)
	
	elif engine.get() == "Youtube":
		webbrowser.open(youtube)
	
	elif engine.get() == "Wikipedia":
		webbrowser.open(wikipedia)
	
	elif engine.get() == "amazon":
		webbrowser.open(amazon)
	
	elif engine.get() == "github":
		webbrowser.open(github)

def search():
	website_name = entry.get()
	
	if website_name != "":
		webbrowser.open(f"https://{website_name}.com/")
	else:
		pass

def chat_with_ai():
	
	urls= {
	"GPT-4" : "https://chatgpt.com/",
	"Gemini 2.5 Pro" : "https://aistudio.google.com/prompts/new_chat",
	"Llama 3.1" : "https://www.meta.ai/",
	"Mistral Ai" : "https://chat.mistral.ai/chat?q=",
	"Perplexity" : "https://www.perplexity.ai/",
	"Qwen 2.5-Max" : "https://chat.qwen.ai/c/guest"
	}
	
	if models.get() in urls:
		webbrowser.open(urls[models.get()])
	
def model_selected(event):
		
	if models.get() != "Choose Model":
		chat_button.config(state=ACTIVE)
		

window = Tk()
window.config(bg="black")
window.geometry("400x715")
window.title("AI Assistant")

title = Label(window,  text="AI assistant", font=("bold", 20),  fg="white", bg="black")
title.pack()

my_image = Image.open("Quick Launch Dashboard/assets/IMG-20250812-WA0006.jpg")
resized = my_image.resize((300, 300))
image = ImageTk.PhotoImage(resized)

face = Label(window , image=image, bg="black",)
face.pack()

command_label = Label(window,  text="Open Any websites", bg="black", fg="white", font=("Times", 15), pady=45)
command_label.pack()

frame = Frame(window, bg="black")
frame.pack()

open_label = Label(frame,  text= "Open : ", bg="black",  fg="white",  font=("arial", 10))
open_label.grid(row=0, column=0)

websites_list = ["Google", "Youtube", "Wikipedia", "amazon", "github"]

default_website = StringVar()
default_website.set(websites_list[0])

engine = ttk.Combobox(frame , textvariable=default_website,  values=websites_list, state="readonly", width=20)
engine.grid(row=0, column=1)

open_button = Button(frame,  text="OPEN", fg="white", bg="black", width=10, command=open_websites)
open_button.grid(row=1, columnspan=2)

open_any_website_label = Label(window,  text= "Open website", bg="black",  fg="white",  font=("arial", 10), pady=15)
open_any_website_label.pack()

frame_1 = Frame(window, bg="black")
frame_1.pack()

entry = Entry(frame_1, fg="white", bg="black", font=("arial",10,"bold"))
entry.grid(row=0, column= 0)

search_button = Button(frame_1, text="Go to website", fg="white", bg="black", pady=6, command=search) 
search_button.grid(row=0, column= 1)

variable = StringVar()
variable.set("Choose Model")

frame_2 = Frame(window,  bg="black")
frame_2.pack(pady=20)

models = ttk.Combobox(frame_2, textvariable=variable,  values=["GPT-4", "Gemini 2.5 Pro", "Llama 3.1", "Mistral Ai", "Perplexity",  "Qwen 2.5-Max"], state="readonly")
models.grid(row=0, column=0)
models.bind("<<ComboboxSelected>>", model_selected)

chat_button = Button(frame_2 , text="Chat with\nAI", fg="white", bg="black", command=chat_with_ai, state= DISABLED)
chat_button.grid(row=1, column=0, pady=10)

window.mainloop()