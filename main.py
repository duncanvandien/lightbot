
import customtkinter as ctk

# Uiterlijk van het programma
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Hoofdvenster
app = ctk.CTk()
app.title("MicroBot V2 Control Center")
app.geometry("900x600")

# Titel
title = ctk.CTkLabel(
    app,
    text="MicroBot V2 Control Center",
    font=("Arial", 26, "bold")
)
title.pack(pady=25)

# Verbindingsstatus
status = ctk.CTkLabel(
    app,
    text="MicroBot: Niet verbonden",
    font=("Arial", 16)
)
status.pack(pady=10)

# Sensorinformatie
sensor_frame = ctk.CTkFrame(app)
sensor_frame.pack(padx=30, pady=20, fill="x")

motion = ctk.CTkLabel(
    sensor_frame,
    text="Bewegingssensor: Geen data",
    font=("Arial", 18)
)
motion.pack(pady=15)

light = ctk.CTkLabel(
    sensor_frame,
    text="Lichtsensor: Geen data",
    font=("Arial", 18)
)
light.pack(pady=15)

# Testknop
def test_connection():
    status.configure(
        text="MicroBot: Testprogramma actief"
    )

button = ctk.CTkButton(
    app,
    text="Test verbinding",
    command=test_connection
)
button.pack(pady=20)

# Programma starten
app.mainloop()
