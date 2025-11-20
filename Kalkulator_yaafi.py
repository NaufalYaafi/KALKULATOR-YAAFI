import tkinter as tk
from ttkbootstrap import Style
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence

def start_kalkulator():
    root = tk.Tk()
    root.title("Kalkulator YAAFI")
    root.geometry("360x600")
    root.iconbitmap("icon.ico")
    style = Style("superhero")

    entry_var = tk.StringVar()
    entry = ttk.Entry(root, textvariable=entry_var, font=('Arial', 28), justify='right')
    entry.grid(row=0, column=0, columnspan=4, sticky='nsew', padx=8, pady=10)
    entry.focus_set()

    tombol = [
        ['7', '8', '9', '/'],
        ['4', '5', '6', '*'],
        ['1', '2', '3', '-'],
        ['0', '.', '=', '+']
    ]

    def tekan(t):
        current = entry_var.get()
        entry_var.set(current + str(t))
        entry.icursor(tk.END)

    def clear():
        entry_var.set("")

    def delete():
        entry_var.set(entry_var.get()[:-1])
        entry.icursor(tk.END)

    def hitung():
        try:
            hasil = eval(entry_var.get())
            entry_var.set(str(hasil))
            entry.icursor(tk.END)
        except:
            entry_var.set("Error")

    for i, baris in enumerate(tombol):
        for j, t in enumerate(baris):
            if t == '=':
                btn = ttk.Button(root, text=t, bootstyle='success', command=hitung)
            else:
                btn = ttk.Button(root, text=t, command=lambda t=t: tekan(t))
            btn.grid(row=i+1, column=j, sticky='nsew', padx=4, pady=4, ipadx=5, ipady=10)

    ttk.Button(root, text='⌫ Delete', bootstyle='warning', command=delete).grid(
        row=5, column=0, columnspan=2, sticky='nsew', padx=4, pady=6, ipady=10)
    ttk.Button(root, text='C Clear', bootstyle='danger', command=clear).grid(
        row=5, column=2, columnspan=2, sticky='nsew', padx=4, pady=6, ipady=10)

    for i in range(6):
        root.rowconfigure(i, weight=1)
    for j in range(4):
        root.columnconfigure(j, weight=1)

    def key_event(event):
        k = event.char
        if k in '0123456789+-*/.':
            tekan(k)
            return "break"
        elif event.keysym == 'Return':
            hitung()
            return "break"
        elif event.keysym == 'BackSpace':
            delete()
            return "break"
        elif event.keysym == 'Escape':
            clear()
            return "break"

    entry.bind("<Key>", key_event)

    root.mainloop()


def show_splash_then_start_app():
    splash_root = tk.Tk()
    splash_root.overrideredirect(True)
    splash_root.geometry("300x300+500+200")
    splash_root.configure(bg="black")

    lbl = tk.Label(splash_root, bg='black')
    lbl.pack(expand=True)

    gif = Image.open("yibo-wangyibo.gif")
    frames = [ImageTk.PhotoImage(frame.copy().convert('RGBA')) for frame in ImageSequence.Iterator(gif)]

    def animate(index=0):
        frame = frames[index]
        lbl.config(image=frame)
        index = (index + 1) % len(frames)
        splash_root.after(100, animate, index)

    def lanjut_ke_kalkulator():
        splash_root.destroy()
        start_kalkulator()

    animate()
    splash_root.after(2000, lanjut_ke_kalkulator)
    splash_root.mainloop()


if __name__ == '__main__':
    show_splash_then_start_app()
