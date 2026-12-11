
import customtkinter as ctk
import serial
import time

COM_PORT = "COM6"
BAUDRATE = 9600

microbot = None
uitlezen_actief = False

# Uiterlijk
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

# Lichtinformatie
sensor_frame = ctk.CTkFrame(app)
sensor_frame.pack(padx=30, pady=20, fill="x")

light = ctk.CTkLabel(
    sensor_frame,
    text="Licht: Wachten op verbinding...",
    font=("Arial", 24, "bold")
)
light.pack(pady=30)


# Verbinding maken
def connect_microbot():
    global microbot, uitlezen_actief

    try:
        if microbot is not None and microbot.is_open:
            status.configure(text="MicroBot: Al verbonden")
            return

        microbot = serial.Serial(
            port=COM_PORT,
            baudrate=BAUDRATE,
            timeout=0
        )

        time.sleep(2)

        # Oude gegevens verwijderen
        microbot.reset_input_buffer()

        status.configure(
            text=f"MicroBot: Verbonden via {COM_PORT}"
        )

        light.configure(
            text="Licht: Verbonden, wachten op sensor..."
        )

        uitlezen_actief = True
        lees_sensoren()

    except serial.SerialException as error:
        microbot = None
        status.configure(
            text=f"Verbinding mislukt: {error}"
        )


# Licht uitlezen
def lees_sensoren():

    global uitlezen_actief

    if not uitlezen_actief:
        return

    if microbot is None or not microbot.is_open:
        return

    try:
        while microbot.in_waiting > 0:

            regel = microbot.readline().decode(
                "utf-8", errors="replace"
            ).strip()

            if regel.startswith("LICHT:"):

                lichtwaarde = regel.split(":")[1].strip()

                if lichtwaarde == "1":

                    light.configure(
                        text="LICHT AAN",
                        text_color="green"
                    )

                elif lichtwaarde == "0":

                    light.configure(
                        text="LICHT UIT",
                        text_color="gray"
                    )

    except serial.SerialException as error:

        status.configure(
            text=f"Sensorfout: {error}"
        )

    app.after(100, lees_sensoren)

# Verbinding testen
def test_connection():

    if microbot is None or not microbot.is_open:
        status.configure(
            text="Maak eerst verbinding!"
        )
        return

    try:
        microbot.write(b"TEST\n")
        status.configure(
            text="Testbericht verstuurd"
        )

    except serial.SerialException as error:
        status.configure(
            text=f"Test mislukt: {error}"
        )


# Afsluiten
def close_program():

    global uitlezen_actief

    uitlezen_actief = False

    if microbot is not None and microbot.is_open:
        microbot.close()

    app.destroy()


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

app.protocol("WM_DELETE_WINDOW", close_program)

app.mainloop()
