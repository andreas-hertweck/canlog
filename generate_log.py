import random

random.seed(42)

def motor_zeile(zeit_ms, drehzahl, temp, zaehler):
    roh = int(drehzahl / 0.25)
    b0 = roh // 256 # oberes Byte
    b1 = roh % 256 # unteres Byte
    # TODO: Bytes für Temperatur (+40) und Zähler ergänzen
    daten = f"{b0:02X} {b1:02X} 00 00 ..."
    return f"{zeit_ms:.1f} 0x1A0 8 {daten}\n"
with open("data/test_run.log", "w") as datei:
    datei.write("# Zeit[ms] ID DLC Daten\n")
    for schritt in range(0, 2000):
        zeit = schritt * 10 + random.random() * 0.8 - 0.4 # kleines Zufallsrauschen auf die Zeit
        # 1 % Wahrscheinlichkeit: Botschaft auslassen
        if random.random() < 0.01:
            continue                     # Rest der Schleife überspringen

        # 0,5 % Wahrscheinlichkeit: kaputte Zeile
        if random.random() < 0.005:
            fehler = random.choice(FEHLERARTEN)
            if fehler == "zeit":
                # TODO: Zeile mit "xx" statt Zeit schreiben
                ...
            elif fehler == "zu_kurz":
                # TODO: Zeile mit DLC 8, aber nur 5 Datenbytes
                ...
            else:
                # TODO: Zeile mit ungültiger ID, z. B. "0xZZZ"
                ...
            continue
        # TODO: Drehzahl langsam ansteigen lassen, Zähler modulo 256
        # TODO: jeden 10. Schritt eine Batterie-Botschaft schreiben