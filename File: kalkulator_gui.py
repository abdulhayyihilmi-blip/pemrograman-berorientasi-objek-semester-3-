import tkinter as tk
from tkinter import messagebox


# b. Menggunakan class untuk mengorganisir komponen GUI
class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu")
        self.root.geometry("350x300")

        # a. Komponen GUI
        self.label_judul = tk.Label(root, text="Konversi Celsius ke Fahrenheit",
                                    font=("Arial", 14, "bold"))
        self.label_judul.pack(pady=15)

        self.label_input = tk.Label(root, text="Suhu dalam Celsius (°C):", font=("Arial", 11))
        self.label_input.pack()

        self.entry_celsius = tk.Entry(root, font=("Arial", 14), justify=tk.CENTER, width=15)
        self.entry_celsius.pack(pady=8)
        self.entry_celsius.focus()
        # Tekan Enter untuk konversi
        self.entry_celsius.bind("<Return>", lambda event: self.konversi())

        self.button_konversi = tk.Button(root, text="Konversi", font=("Arial", 12),
                                         width=12, command=self.konversi)
        self.button_konversi.pack(pady=5)

        self.button_reset = tk.Button(root, text="Reset", font=("Arial", 12),
                                      width=12, command=self.reset)
        self.button_reset.pack(pady=5)

        self.label_hasil = tk.Label(root, text="Hasil: -", font=("Arial", 14, "bold"),
                                    fg="blue")
        self.label_hasil.pack(pady=15)

    @staticmethod
    def celsius_ke_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32

    def konversi(self):
        teks = self.entry_celsius.get().strip().replace(",", ".")

        # c. Validasi input
        if not teks:
            messagebox.showwarning("Peringatan", "Input tidak boleh kosong!")
            return

        try:
            celsius = float(teks)
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")
            self.entry_celsius.delete(0, tk.END)
            self.entry_celsius.focus()
            return

        if celsius < -273.15:
            messagebox.showerror("Error", "Suhu tidak boleh di bawah nol mutlak (-273.15 °C)!")
            return

        fahrenheit = self.celsius_ke_fahrenheit(celsius)
        self.label_hasil.config(text=f"Hasil: {celsius:g} °C = {fahrenheit:.2f} °F")

    def reset(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")
        self.entry_celsius.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop()