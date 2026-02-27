import tkinter as tk
from tkinter import ttk, filedialog
import main

ydl_opts = {}

# make the single downloading work

def choose_output_path():
    folder_path = filedialog.askdirectory(title="Select a directory")
    output_path = str(folder_path) + r'/%(title)s.%(ext)s'
    return output_path

def audio_download(window):
    global ydl_opts
    ydl_opts = {
        'format': 'bestaudio',
        'outtmpl': choose_output_path(),
    }
    window.destroy()
    return ydl_opts

def video_download(window):
    global ydl_opts
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': choose_output_path(),
    }
    window.destroy()
    return ydl_opts


def start_window():

    root = tk.Tk()
    root.resizable(False, False)
    root.title("Bulk Video Downloader")

    def add_placeholder(entry_widget, text:str):
        if len(entry_widget.get()) == 0:
            entry_widget.insert(0, text)

        def on_focus_in(event):
            if text in entry_widget.get():
                entry_widget.delete(0, tk.END)
            
        def on_focus_out(event):
            if entry_widget.get() == "":
                entry_widget.insert(0, text)
                  
        entry_widget.bind("<FocusIn>", on_focus_in)
        entry_widget.bind("<FocusOut>", on_focus_out)

    def _audio_download():
        audio_download(root)
    def _video_download():
        video_download(root)
    
    def show_single_download_widgets():

        audio_btn.grid_forget()
        video_btn.grid_forget()
        single_btn.grid_forget()
        close_btn.grid_forget()

        single_url_entry.grid(column=0, row=2, sticky='ew', padx=5, pady=5, columnspan=2)
        single_audio_btn.grid(column=0, row=3, sticky='ew', padx=5, pady=5)
        single_video_btn.grid(column=1, row=3, sticky='ew', padx=5, pady=5)
        single_cancel_btn.grid(column=0, row=4, sticky='ew', padx=5, pady=5, columnspan=2)

        add_placeholder(single_url_entry, "Enter the URL...")

    def hide_single_download_widgets():
        single_url_entry.grid_forget()
        single_audio_btn.grid_forget()
        single_video_btn.grid_forget()
        single_cancel_btn.grid_forget()
        single_url_entry.delete(0, tk.END)

        audio_btn.grid(column=0, row=0, sticky='ew', padx=5, pady=5)
        video_btn.grid(column=1, row=0, sticky='ew', padx=5, pady=5)
        single_btn.grid(column=0, row=1, sticky='ew', padx=5, pady=5)
        close_btn.grid(column=1, row=1, sticky='ew', padx=5, pady=5)

    style = ttk.Style()
    style.configure("TButton", font=("Helvetica", 14))
    
    # start window widget
    single_btn = ttk.Button(root, text="Single", command=show_single_download_widgets)
    audio_btn = ttk.Button(root, text="Audio", command=_audio_download)
    video_btn = ttk.Button(root, text="Video", command=_video_download)
    close_btn = ttk.Button(root, text="Close", command=root.destroy)

    audio_btn.grid(column=0, row=0, sticky='ew', padx=5, pady=5)
    video_btn.grid(column=1, row=0, sticky='ew', padx=5, pady=5)
    single_btn.grid(column=0, row=1, sticky='ew', padx=5, pady=5)
    close_btn.grid(column=1, row=1, sticky='ew', padx=5, pady=5)

    # single downloader widgets
    single_url_var = tk.StringVar()
    single_url_entry = tk.Entry(root, textvariable=single_url_var, font=("Helvetica", 14))
    single_audio_btn = ttk.Button(root, text="Audio", command=_audio_download)
    single_video_btn = ttk.Button(root, text="Video", command=_video_download)
    single_cancel_btn = ttk.Button(root, text="Cancel", command=hide_single_download_widgets)

    root.update_idletasks()
    root_width = root.winfo_width()
    root_height = root.winfo_height()

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x_pos = (screen_width / 2) - (root_width / 2)
    y_pos = (screen_height / 2) - (root_height / 2)

    root.geometry(f"+{int(x_pos)}+{int(y_pos)}")  

    root.mainloop()

    return ydl_opts

if __name__ == "__main__":
    main.main()
    