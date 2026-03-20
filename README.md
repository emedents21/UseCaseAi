# 🍏 Mac Remote Control (Flask MVP)

Jednoduchý, ale výkonný HTTP server napsaný v **Pythonu**, který ti umožní ovládat tvůj Mac na dálku přes webový prohlížeč v telefonu. Už žádné vstávání z postele, když chceš přepnout písničku nebo uspat počítač!


## 🛠️ Technologie
- **Backend:** Python 3 + Flask
- **Frontend:** HTML5, CSS3 (Flexbox/Grid), FontAwesome ikony
- **OS Bridge:** AppleScript (přes `subprocess` v Pythonu)

## 📦 Jak to spustit
1. **Instalace závislostí:**
   ```bash
   pip install flask
2. **Spuštění serveru:**
   ```bash
   python3 app.py
3. **Připojení z mobiluu:**
   ```bash
   Zjisti svou lokální IP adresu: ipconfig getifaddr en0
   V telefonu zadej: http://<TVOJE_IP>:5000