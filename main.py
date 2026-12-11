
import customtkinter as ctk
import serial
import time

COM_PORT = "COM6"
BAUDRATE = 9600

microbot = None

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


# Verbinding maken
def connect_microbot():
    global microbot

    try:
        if microbot is not None and microbot.is_open:
            status.configure(text="MicroBot: Al verbonden")
            return

        microbot = serial.Serial(
            port=COM_PORT,
            baudrate=BAUDRATE,
            timeout=2
        )

        time.sleep(2)

        status.configure(
            text=f"MicroBot: Verbonden via {COM_PORT}"
        )

    except serial.SerialException as error:
        microbot = None
        status.configure(
            text=f"MicroBot: Verbinden mislukt - {error}"
        )


# Verbinding testen
def test_connection():
    if microbot is None or not microbot.is_open:
        status.configure(
            text="MicroBot: Maak eerst verbinding!"
        )
        return

    try:
        # Stuur een testbericht
        microbot.reset_input_buffer()
        microbot.write(b"TEST\n")

        # Wacht op antwoord van de MicroBot
        antwoord = microbot.readline().decode(
            "utf-8", errors="replace"
        ).strip()

        if antwoord:
            status.configure(
                text=f"MicroBot: Test geslaagd - {antwoord}"
            )
        else:
            status.configure(
                text="MicroBot: Geen antwoord ontvangen"
            )

    except serial.SerialException as error:
        status.configure(
            text=f"MicroBot: Test mislukt - {error}"
        )


# Knoppen
connect_button = ctk.CTkButton(
    app,
    text="Connectie maken",
    command=connect_microbot
)
connect_button.pack(pady=10)

test_button = ctk.CTkButton(
    app,
    text="Test connectie",
    command=test_connection
)
test_button.pack(pady=10)


# Verbinding netjes sluiten bij afsluiten
def close_program():
    global microbot

    if microbot is not None and microbot.is_open:
        microbot.close()

    app.destroy()


app.protocol("WM_DELETE_WINDOW", close_program)

# Programma starten
app.mainloop()
