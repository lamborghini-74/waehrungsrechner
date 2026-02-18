import tkinter as tk


def umrechnen():
    try:
        # Rechnet Euro in Yen um (Kurs ca. 160)
        yen = float(eingabe.get()) * 160.50
        ergebnis_label.config(text=f"{yen:.2f} JPY")
    except ValueError:
        ergebnis_label.config(text="Bitte Zahl eingeben")

root = tk.Tk()
root.title("Währungsrechner")
root.geometry("300x200")

eingabe = tk.Entry(root)
eingabe.pack(pady=10)

btn = tk.Button(root, text="Euro in Yen umrechnen", command=umrechnen)
btn.pack(pady=10)

ergebnis_label = tk.Label(root, text="Ergebnis erscheint hier")
ergebnis_label.pack(pady=10)

# --- NEUES FEATURE: Anzeige des Wechselkurses ---
kurs_label = tk.Label(root, text="Kurs: 1 € = 160.50 JPY")
kurs_label.config(font=("Arial", 8))
kurs_label.pack()
# --- ENDE FEATURE ---

root.mainloop()
