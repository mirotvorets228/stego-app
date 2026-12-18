import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from stegano import lsb
from PIL import Image

# --- Функции ---

def encode_image():
    input_path = filedialog.askopenfilename(
        title="Выберите исходное фото",
        filetypes=[
            ("Все изображения", "*.png *.jpg *.jpeg *.bmp *.webp"),
            ("Все файлы", "*.*")
        ]
    )
    if not input_path:
        return

    secret_text = text_input.get("1.0", tk.END).strip()
    if not secret_text:
        messagebox.showwarning("Внимание", "Сначала введите текст, который нужно спрятать!")
        return

    output_path = filedialog.asksaveasfilename(
        title="Сохранить модифицированное фото как...",
        defaultextension=".png",
        filetypes=[("PNG изображение (без потери данных)", "*.png")]
    )
    if not output_path:
        return

    try:
        img = Image.open(input_path).convert("RGB")
        secret_img = lsb.hide(img, secret_text)
        secret_img.save(output_path)

        messagebox.showinfo("Готово!", f"Текст успешно зашит в фото!\nФайл сохранен:\n{output_path}")
        text_input.delete("1.0", tk.END)
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось обработать фото:\n{e}")

def decode_image():
    input_path = filedialog.askopenfilename(
        title="Выберите фото с секретом",
        filetypes=[
            ("PNG изображения", "*.png"),
            ("Все изображения", "*.png *.jpg *.jpeg *.bmp"),
            ("Все файлы", "*.*")
        ]
    )
    if not input_path:
        return

    try:
        secret = lsb.reveal(input_path)
        text_output.config(state="normal")
        text_output.delete("1.0", tk.END)
        
        if secret:
            text_output.insert("1.0", secret)
        else:
            text_output.insert("1.0", "[В этом изображении не найдено скрытого текста]")
            
        text_output.config(state="disabled")
    except Exception:
        text_output.config(state="normal")
        text_output.delete("1.0", tk.END)
        text_output.insert("1.0", "[Ошибка: скрытый текст не обнаружен или файл поврежден]")
        text_output.config(state="disabled")

# --- Настройка графического окна ---

root = tk.Tk()
root.title("Стеганография: Текст в фото")
root.geometry("450x340")
root.resizable(False, False)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# --- Вкладка 1: Запись текста ---
tab_encode = ttk.Frame(notebook)
notebook.add(tab_encode, text="  Записать текст в фото  ")

tk.Label(tab_encode, text="Введите текст для шифрования:", font=("Arial", 10)).pack(anchor="w", padx=10, pady=(10, 5))

# Жестко задаем белый фон и черный текст
text_input = tk.Text(tab_encode, height=8, width=50, font=("Arial", 10), bg="white", fg="black", insertbackground="black")
text_input.pack(padx=10, pady=5)

btn_encode = tk.Button(
    tab_encode, 
    text="Загрузить фото и сохранить с текстом", 
    command=encode_image, 
    bg="#4CAF50", 
    fg="white", 
    font=("Arial", 10, "bold"),
    pady=5
)
btn_encode.pack(fill="x", padx=10, pady=15)

# --- Вкладка 2: Расшифровка ---
tab_decode = ttk.Frame(notebook)
notebook.add(tab_decode, text="  Расшифровать фото  ")

btn_decode = tk.Button(
    tab_decode, 
    text="Выбрать фото и прочитать текст", 
    command=decode_image, 
    bg="#2196F3", 
    fg="white", 
    font=("Arial", 10, "bold"),
    pady=5
)
btn_decode.pack(fill="x", padx=10, pady=(15, 10))

tk.Label(tab_decode, text="Расшифрованный текст:", font=("Arial", 10)).pack(anchor="w", padx=10, pady=(5, 5))

# Жестко задаем светло-серый фон и черный текст
text_output = tk.Text(tab_decode, height=8, width=50, font=("Arial", 10), state="disabled", bg="#f4f4f4", fg="black")
text_output.pack(padx=10, pady=5)

root.mainloop()
