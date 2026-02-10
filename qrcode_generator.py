import tkinter as tk
from tkinter import messagebox, filedialog
import qrcode
from PIL import Image, ImageTk
import os
import datetime

# Function to generate QR code
def generate_qr():
    data = entry.get()
    if not data:
        messagebox.showerror("Error", "Please enter some text or URL to generate the QR code.")
        return

    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        # Create QR code image
        global qr_image
        qr_image = qr.make_image(fill_color=color_fg.get(), back_color=color_bg.get())
        qr_image.save("qrcode.png")

        # Display QR code in the GUI
        qr_img_tk = ImageTk.PhotoImage(Image.open("qrcode.png"))
        qr_label.configure(image=qr_img_tk)
        qr_label.image = qr_img_tk

        # Log the generated QR code
        log_qr_generation(data)
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# Function to save QR code to file
def save_qr():
    if 'qr_image' not in globals():
        messagebox.showerror("Error", "No QR code generated to save.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
    )
    if file_path:
        qr_image.save(file_path)
        messagebox.showinfo("Success", f"QR Code saved to {file_path}")

# Function to scan QR code from an image file
def scan_qr():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.png;*.jpg;*.jpeg"), ("All files", "*.*")]
    )
    if file_path:
        try:
            from pyzbar.pyzbar import decode
            from PIL import Image
            decoded_data = decode(Image.open(file_path))
            if decoded_data:
                result = decoded_data[0].data.decode("utf-8")
                messagebox.showinfo("QR Code Content", f"Scanned Content: {result}")
            else:
                messagebox.showerror("Error", "No QR code found in the image.")
        except ImportError:
            messagebox.showerror("Error", "Please install pyzbar library for scanning QR codes.")

# Function to log QR code generation
def log_qr_generation(data):
    log_file = "qr_code_log.txt"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as file:
        file.write(f"[{timestamp}] QR Code Generated: {data}\n")

# Function to view QR code generation history
def view_log():
    log_file = "qr_code_log.txt"
    if os.path.exists(log_file):
        with open(log_file, "r") as file:
            log_content = file.read()
        log_window = tk.Toplevel(root)
        log_window.title("QR Code Generation History")
        log_window.geometry("500x400")
        log_text = tk.Text(log_window, wrap=tk.WORD, font=("Arial", 12))
        log_text.insert(tk.END, log_content)
        log_text.config(state=tk.DISABLED)
        log_text.pack(fill=tk.BOTH, expand=True)
    else:
        messagebox.showinfo("Info", "No QR code generation history found.")

# Set up the main application window
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("600x700")
root.configure(bg="#02270A")

# Header label
header_label = tk.Label(root, text="QR Code Generator", font=("Arial", 24, "bold"), bg="#6FF9B9", fg="#02270A", padx=10, pady=10)
header_label.pack(fill=tk.X)

# Frame for entry and color options
frame = tk.Frame(root, bg="#02270A")
frame.pack(pady=20)

# Entry field for text or URL
entry_label = tk.Label(frame, text="Enter text or URL:", font=("Arial", 14), bg="#02270A", fg="#6FF9B9")
entry_label.grid(row=0, column=0, sticky=tk.W, pady=5)

entry = tk.Entry(frame, width=40, font=("Arial", 12))
entry.grid(row=0, column=1, pady=5, padx=10)

# Color selection for QR code
color_fg_label = tk.Label(frame, text="Foreground Color:", font=("Arial", 14), bg="#02270A", fg="#6FF9B9")
color_fg_label.grid(row=1, column=0, sticky=tk.W, pady=5)

color_fg = tk.StringVar(value="black")
color_fg_entry = tk.Entry(frame, textvariable=color_fg, width=20, font=("Arial", 12))
color_fg_entry.grid(row=1, column=1, pady=5, padx=10)

color_bg_label = tk.Label(frame, text="Background Color:", font=("Arial", 14), bg="#02270A", fg="#6FF9B9")
color_bg_label.grid(row=2, column=0, sticky=tk.W, pady=5)

color_bg = tk.StringVar(value="white")
color_bg_entry = tk.Entry(frame, textvariable=color_bg, width=20, font=("Arial", 12))
color_bg_entry.grid(row=2, column=1, pady=5, padx=10)

# Button frame
button_frame = tk.Frame(root, bg="#02270A")
button_frame.pack(pady=10)

# Button to generate QR code
generate_button = tk.Button(button_frame, text="Generate QR Code", command=generate_qr, font=("Arial", 12), bg="#6FF9B9", fg="#02270A", padx=20, pady=5)
generate_button.grid(row=0, column=0, padx=10)

# Button to save QR code
save_button = tk.Button(button_frame, text="Save QR Code", command=save_qr, font=("Arial", 12), bg="#6FF9B9", fg="#02270A", padx=20, pady=5)
save_button.grid(row=0, column=1, padx=10)

# Button to scan QR code from file
scan_button = tk.Button(button_frame, text="Scan QR Code from File", command=scan_qr, font=("Arial", 12), bg="#6FF9B9", fg="#02270A", padx=20, pady=5)
scan_button.grid(row=0, column=2, padx=10)

# Button to view QR code generation history
log_button = tk.Button(button_frame, text="View History", command=view_log, font=("Arial", 12), bg="#6FF9B9", fg="#02270A", padx=20, pady=5)
log_button.grid(row=0, column=3, padx=10)

# Label to display the generated QR code
qr_label = tk.Label(root, bg="#02270A")
qr_label.pack(pady=20)

# Footer label
footer_label = tk.Label(root, text="Developed by YourName", font=("Arial", 10), bg="#6FF9B9", fg="#02270A", pady=5)
footer_label.pack(fill=tk.X)

# Run the Tkinter event loop
root.mainloop()
