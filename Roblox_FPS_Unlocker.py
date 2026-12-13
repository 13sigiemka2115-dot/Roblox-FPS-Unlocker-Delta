import ctypes
import os
import random
import socket
import subprocess
import sys
import tempfile
import time

pc = socket.gethostname()
user = os.environ.get("USERNAME", "User")
u32 = ctypes.windll.user32

u32.MessageBeep(0x30)
u32.MessageBoxW(
    0,
    f"Microsoft Defender SmartScreen zablokował nieznane połączenie.\n\nKomputer: {pc}\nWykryto: Backdoor:Win32/PakistanRAT.A",
    "Zabezpieczenia Windows",
    0x30 | 0x1000,
)

time.sleep(0.4)

u32.MessageBeep(0x10)
wybor = u32.MessageBoxW(
    0,
    "Wykryto 52 podejrzane pakiety na karcie sieciowej z IP 39.42.184.112 (Islamabad, Pakistan).\n\nOdłączyć kartę sieciową?",
    "Zapora Windows Defender",
    0x14 | 0x1000,
)

if wybor == 6:
    u32.MessageBeep(0x30)
    u32.MessageBoxW(
        0,
        "Błąd sterownika karty sieciowej (0x80070422).\nNie udało się zablokować połączenia, uruchamiam konsolę awaryjną...",
        "Menedżer urządzeń",
        0x30 | 0x1000,
    )
else:
    u32.MessageBeep(0x10)
    u32.MessageBoxW(
        0,
        "Odmowa! Zdalny host przejął wiersz poleceń...",
        "Alert bezpieczeństwa",
        0x10 | 0x1000,
    )

time.sleep(0.3)

skrypt_cmd = f"""import os, time, random, ctypes, subprocess

os.system("color 0C")
os.system("title C:\\\\Windows\\\\System32\\\\cmd.exe")
os.system("cls")

ctypes.windll.user32.MessageBeep(0x10)
print("=========================================================")
print("  [!] SYSTEM ZAINFEKOWANY - POLACZENIE Z PAKISTANU [!]")
print("=========================================================")
print("Komputer:   {pc} ({user})")
print("IP:         39.42.184.112 [Islamabad, Pakistan]")
print("Defender:   WYLACZONY")
print("Siec:       PRZEJETA")
print("=========================================================\\n")

subprocess.Popen(["powershell", "-WindowStyle", "Hidden", "-Command", 'Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak("Critical security alert. System compromised.")'])

time.sleep(1.1)
print("[*] Pakowanie danych z dysku...\\n")

for i in range(1, 101):
    bar = "#" * (i // 2) + "-" * (50 - (i // 2))
    print(f"\\r    Wysylanie: [{{bar}}] {{i}}%", end="", flush=True)
    time.sleep(random.uniform(0.02, 0.05))

print("\\n\\n[!] Wyslano. Usuwanie plikow systemowych...\\n")
time.sleep(0.7)

pliki = [
    "C:\\\\Users\\\\{user}\\\\AppData\\\\Local\\\\Google\\\\Chrome\\\\User Data\\\\Default\\\\Login Data",
    "C:\\\\Users\\\\{user}\\\\AppData\\\\Roaming\\\\Discord\\\\Local Storage\\\\leveldb\\\\000005.ldb",
    "C:\\\\Users\\\\{user}\\\\Desktop\\\\TAJNE PLIKI KOREI POLNOCNEJ\\\\CHLEBEK-BANANOWY-PYSZNY.txt",
    "C:\\\\Users\\\\{user}\\\\Documents\\\\Hasla.txt",
    "C:\\\\Windows\\\\System32\\\\drivers\\\\nvlddmkm.sys",
    "C:\\\\Windows\\\\System32\\\\kernel32.dll",
    "C:\\\\Windows\\\\System32\\\\ntoskrnl.exe",
    "C:\\\\Windows\\\\System32\\\\winlogon.exe",
    "C:\\\\Windows\\\\System32\\\\lsass.exe",
    "C:\\\\Windows\\\\System32\\\\svchost.exe",
    "C:\\\\Windows\\\\System32\\\\hal.dll",
    "C:\\\\Windows\\\\System32\\\\bootmgr",
    "C:\\\\Windows\\\\System32\\\\config\\\\SAM",
    "C:\\\\Windows\\\\System32\\\\config\\\\SYSTEM",
    "C:\\\\Windows\\\\System32\\\\csrss.exe",
    "C:\\\\Windows\\\\System32\\\\services.exe",
    "C:\\\\Windows\\\\explorer.exe",
    "C:\\\\Boot\\\\BCD"
]

for p in pliki:
    tag = random.choice(["[SKOPIOWANO]", "[USUNIETO]  "])
    print(f"    {{tag}} {{p}}")
    time.sleep(random.uniform(0.04, 0.14))

ctypes.windll.user32.MessageBeep(0x10)
print("\\n[!] AWARIA SYSTEMU - ZAMYKANIE...")
time.sleep(1.5)
"""

with tempfile.NamedTemporaryFile(
    mode="w", suffix=".py", delete=False, encoding="utf-8"
) as f:
    f.write(skrypt_cmd)
    tmp_path = f.name

try:
    subprocess.run(
        [sys.executable.replace("pythonw.exe", "python.exe"), tmp_path]
    )
finally:
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

u32.MessageBeep(0x40)
u32.MessageBoxW(
    0,
    f"Ziomuś ({user}), wszystko jest git — żadne pliki na {pc} nie zostały ruszone, a sieć działa normalnie!\n\n"
    "Pamiętaj:\n"
    "1. Nie pobieraj i nie odpalaj nic z internetu bez sprawdzenia, bo prawdziwy wirus może ukraść Twoje hasła, przejść na inne urządzenia w sieci i usunąć system.\n"
    "2. Wejdź w 'Zabezpieczenia Windows' i upewnij się, że Windows Defender nie jest wyłączony.\n"
    "3. Jeśli podejrzewasz, że antywirus jest wyłączony albo masz wirusa — pobierz darmowy Malwarebytes i przeskanuj komputer!",
    "Koniec testu bezpieczeństwa",
    0x40 | 0x1000,
)

sys.exit()
