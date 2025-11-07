import qrcode
from tkinter import *


img_reference = None 

def generate_qr_code():
    """
    QR-code generation
    """
    global img_reference
    url = entr.get()
    
    if not url:
        label_1.config(text="Введіть URL для генерації QR-коду!", image="")
        return
        
    
    qr_image = qrcode.make(url)
    qr_image.save("qrcode.png")
    
    
    img = PhotoImage(file="qrcode.png")
    
    
    img_reference = img 
    
    
    label_1.config(image=img_reference, text="") 
    root.update_idletasks()

def clear_entry():
    """Очищує поле введення (Entry) та Label."""
    entr.delete(0, END) 
    label_1.config(text="QR-код буде тут", image="")
    global img_reference
    img_reference = None 

def paste_from_clipboard():
    """Вставляє вміст буфера обміну у поле Entry."""
    try:
        
        content = root.clipboard_get()
        
        
        entr.delete(0, END)
        
        
        entr.insert(0, content)
        
    except TclError:
        
        label_1.config(text="Буфер обміну порожній або містить нетекстові дані!", image="")


root=Tk()
root.geometry("480x640")
root.title("Генератор QR-коду")


entr=Entry(root,
           width=40,
           font=('Arial',14))
entr.pack(pady=10)


button_frame = Frame(root)
button_frame.pack(pady=5)


btn_paste=Button(button_frame,
                 text="Вставити",
                 command=paste_from_clipboard)
btn_paste.pack(side=LEFT, padx=5)


btn_generate=Button(button_frame,
                    text="Згенерувати QR",
                    command=generate_qr_code)
btn_generate.pack(side=LEFT, padx=5)


btn_clear=Button(button_frame,
                 text="Очистити",
                 command=clear_entry)
btn_clear.pack(side=LEFT, padx=5)


label_1=Label(root,text="QR-код буде тут")
label_1.pack(pady=10)
help(generate_qr_code)
root.mainloop()