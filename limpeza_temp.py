import os
import shutil
import tempfile
import tkinter as tk
from tkinter import messagebox

def limpar_pasta(pasta):
    if not os.path.exists(pasta):
        return
    for item in os.listdir(pasta):
        caminho = os.path.join(pasta, item)
        try:
            if os.path.isfile(caminho) or os.path.islink(caminho):
                os.remove(caminho)
            elif os.path.isdir(caminho):
                shutil.rmtree(caminho, ignore_errors=True)
        except:
            pass

def iniciar_limpeza():
    btn.config(state="disabled")
    limpar_pasta(tempfile.gettempdir())
    limpar_pasta(r"C:\Windows\Temp")
    limpar_pasta(r"C:\Windows\Prefetch")
    limpar_pasta(r"C:\Windows\SoftwareDistribution\Download")
    messagebox.showinfo("Concluído", "✅ Limpeza de arquivos temporários concluída!")
    btn.config(state="normal")

# Interface gráfica
root = tk.Tk()
root.title("Limpador de Temporários")
root.geometry("350x150")
root.resizable(False, False)

label = tk.Label(root, text="Clique no botão para limpar arquivos temporários", wraplength=300)
label.pack(pady=20)

btn = tk.Button(root, text="Iniciar Limpeza", command=iniciar_limpeza, width=20)
btn.pack(pady=10)

root.mainloop()
