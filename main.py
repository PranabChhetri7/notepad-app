from tkinter import font
from tkinter import font, filedialog, simpledialog, messagebox
import tkinter as tk
from tkinter import filedialog

# Create main window
root = tk.Tk()
root.title("My Notepad")
root.geometry("800x600")
current_file = None

# Create text area
text_area = tk.Text(root, wrap="word")
text_area.pack(expand=True, fill="both")

status_bar = tk.Label(root, text="Words: 0 | Characters: 0", anchor="e")
status_bar.pack(fill="x")
# FONT SETUP
current_font = font.Font(family="Arial", size=12)
text_area.configure(font=current_font)

# ---------------- FILE FUNCTIONS ---------------- #

def new_file():
    global current_file
    text_area.delete(1.0, tk.END)
    current_file = None
    root.title("Untitled - My Notepad")


def open_file():
    global current_file
    file = filedialog.askopenfile(mode='r')
    if file:
        current_file = file.name
        content = file.read()
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, content)
        root.title(f"{current_file} - My Notepad")


def save_file():
    global current_file
    if current_file:
        with open(current_file, 'w') as file:
            file.write(text_area.get(1.0, tk.END))
    else:
        file = filedialog.asksaveasfile(mode='w')
        if file:
            current_file = file.name
            file.write(text_area.get(1.0, tk.END))
            root.title(f"{current_file} - My Notepad")

# ---------------- MENU ---------------- #

menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)



def cut_text():
    text_area.event_generate("<<Cut>>")

def copy_text():
    text_area.event_generate("<<Copy>>")

def paste_text():
    text_area.event_generate("<<Paste>>")


edit_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Edit", menu=edit_menu)

edit_menu.add_command(label="Cut", command=cut_text)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)



root.bind("<Control-n>", lambda event: new_file())
root.bind("<Control-o>", lambda event: open_file())
root.bind("<Control-s>", lambda event: save_file())

root.bind("<Control-x>", lambda event: cut_text())
root.bind("<Control-c>", lambda event: copy_text())
root.bind("<Control-v>", lambda event: paste_text())

root.bind("<Control-plus>", lambda e: increase_font())
root.bind("<Control-minus>", lambda e: decrease_font())


# ---------------- VIEW FUNCTIONS ---------------- #

def toggle_dark_mode():
    bg = text_area.cget("bg")

    if bg == "white":
        text_area.config(bg="#1e1e1e", fg="white", insertbackground="white")
    else:
        text_area.config(bg="white", fg="black", insertbackground="black")


def increase_font():
    size = current_font['size']
    current_font.configure(size=size + 2)


def decrease_font():
    size = current_font['size']
    current_font.configure(size=size - 2)


def set_font_style(style):
    current_font.configure(family=style)

# ---------------- TOOLS FUNCTIONS ---------------- #

def find_text():
    search = simpledialog.askstring("Find", "Enter text:")
    if search:
        text_area.tag_remove("highlight", "1.0", tk.END)
        start = "1.0"
        while True:
            pos = text_area.search(search, start, stopindex=tk.END)
            if not pos:
                break
            end = f"{pos}+{len(search)}c"
            text_area.tag_add("highlight", pos, end)
            start = end
        text_area.tag_config("highlight", background="yellow")


def replace_text():
    find = simpledialog.askstring("Find", "Find:")
    replace = simpledialog.askstring("Replace", "Replace with:")

    if find and replace:
        content = text_area.get(1.0, tk.END)
        new_content = content.replace(find, replace)
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, new_content)


def word_count():
    text = text_area.get(1.0, tk.END)
    words = len(text.split())
    chars = len(text)
    messagebox.showinfo("Word Count", f"Words: {words}\nCharacters: {chars}")

def update_status(event=None):
    text = text_area.get(1.0, tk.END)
    words = len(text.split())
    chars = len(text)
    status_bar.config(text=f"Words: {words} | Characters: {chars}")

text_area.bind("<KeyRelease>", update_status)
# ---------------- VIEW MENU ---------------- #

view_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="View", menu=view_menu)

view_menu.add_command(label="Toggle Dark Mode", command=toggle_dark_mode)
view_menu.add_separator()
view_menu.add_command(label="Increase Font", command=increase_font)
view_menu.add_command(label="Decrease Font", command=decrease_font)

# Font submenu
font_menu = tk.Menu(view_menu, tearoff=0)
view_menu.add_cascade(label="Font Style", menu=font_menu)

font_menu.add_command(label="Arial", command=lambda: set_font_style("Arial"))
font_menu.add_command(label="Times New Roman", command=lambda: set_font_style("Times New Roman"))
font_menu.add_command(label="Courier", command=lambda: set_font_style("Courier"))     

# ---------------- TOOLS MENU ---------------- #

tools_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Tools", menu=tools_menu)

tools_menu.add_command(label="Find", command=find_text)
tools_menu.add_command(label="Replace", command=replace_text)
tools_menu.add_separator()
tools_menu.add_command(label="Word Count", command=word_count)

   

# Run app
root.mainloop()