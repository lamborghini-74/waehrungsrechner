import tkinter as tk
import math
import random

class GluecksradApp:
    def __init__(self, root):
        self.root = root
        root.title("Glücksrad")
        self.width = 500
        self.height = 520
        self.canvas = tk.Canvas(root, width=self.width, height=self.height, bg="white")
        self.canvas.pack()

        # Konfiguration des Rads: Labels und Farben
        self.sectors = [
            "100", "200", "300", "Bankrott", "500", "600", "Lose", "800",
            "900", "Freifahrt", "1000", "2000"
        ]
        self.colors = ["#FF9999", "#FFE699", "#B3E6B3", "#CFCFCF",
                       "#D1E0FF", "#FFCCE5", "#FFF2CC", "#E6CCFF",
                       "#FFDDCC", "#CCFFCC", "#CCE5FF", "#FFD1B3"]
        self.n = len(self.sectors)
        self.radius = 200
        self.center = (self.width//2, self.height//2 - 10)

        # Drehzustand
        self.angle_offset = 0.0  # in Grad
        self.angular_velocity = 0.0  # Grad pro Frame
        self.spinning = False

        # Buttons und Anzeige
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=6)
        self.spin_btn = tk.Button(btn_frame, text="Drehen", command=self.start_spin, width=12)
        self.spin_btn.pack(side="left", padx=5)
        self.reset_btn = tk.Button(btn_frame, text="Reset", command=self.reset, width=12)
        self.reset_btn.pack(side="left", padx=5)
        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack()

        self.draw_wheel()
        self.draw_pointer()

    def draw_wheel(self, highlight_index=None):
        self.canvas.delete("wheel")
        cx, cy = self.center
        start_angle = self.angle_offset
        extent = 360 / self.n
        bbox = (cx - self.radius, cy - self.radius, cx + self.radius, cy + self.radius)
        for i in range(self.n):
            a1 = start_angle + i * extent
            color = self.colors[i % len(self.colors)]
            tag = f"sector{i}"
            self.canvas.create_arc(bbox, start=a1, extent=extent, fill=color, outline="black", tags=("wheel", tag))
            # Label in der Mitte des Sektors
            mid_angle = math.radians(a1 + extent/2)
            tx = cx + (self.radius*0.6) * math.cos(mid_angle)
            ty = cy + (self.radius*0.6) * math.sin(mid_angle)
            self.canvas.create_text(tx, ty, text=self.sectors[i], font=("Arial", 12, "bold"), tags=("wheel",))
        # Highlight ausgewählten Sektors
        if highlight_index is not None:
            a1 = start_angle + highlight_index * extent
            self.canvas.create_arc(bbox, start=a1, extent=extent, fill="", outline="red", width=4, tags=("wheel",))

    def draw_pointer(self):
        # Einfacher Pfeil oben
        cx, cy = self.center
        p = [(cx, cy - self.radius - 10), (cx-12, cy - self.radius + 10), (cx+12, cy - self.radius + 10)]
        self.canvas.delete("pointer")
        self.canvas.create_polygon(p, fill="black", tags=("pointer",))

    def start_spin(self):
        if self.spinning:
            return
        self.spinning = True
        self.result_label.config(text="")
        # Zufällige Anfangsgeschwindigkeit und Abbremsung
        self.angular_velocity = random.uniform(20, 40)  # Grad pro Frame (will decelerate)
        self.deceleration = random.uniform(0.02, 0.06)  # Geschwindigkeitssenkung pro Frame
        self._animate()

    def _animate(self):
        if not self.spinning:
            return
        # Update Winkel
        self.angle_offset = (self.angle_offset + self.angular_velocity) % 360
        # Leichtes Abbremsen
        self.angular_velocity = max(0.0, self.angular_velocity - self.deceleration)
        self.draw_wheel()
        self.draw_pointer()
        if self.angular_velocity <= 0.01:
            self.spinning = False
            self.finish_spin()
        else:
            # ungefähr 16-20 ms pro Frame ~ 60 FPS
            self.root.after(16, self._animate)

    def finish_spin(self):
        # Bestimme welches Segment oben ist (Pfeil zeigt nach -90 Grad im Canvas-System)
        # Wir definieren 0 Grad als auf der rechten Seite, anti-clockwise, daher rechnen wir um.
        top_angle = (-self.angle_offset + 90) % 360  # Winkel relativ zum Sektorstart
        extent = 360 / self.n
        index = int(top_angle // extent) % self.n
        self.draw_wheel(highlight_index=index)
        self.result_label.config(text=f"Gewonnen: {self.sectors[index]}")

    def reset(self):
        if self.spinning:
            return
        self.angle_offset = 0.0
        self.angular_velocity = 0.0
        self.result_label.config(text="")
        self.draw_wheel()
        self.draw_pointer()

if __name__ == "__main__":
    root = tk.Tk()
    app = GluecksradApp(root)
    root.mainloop()