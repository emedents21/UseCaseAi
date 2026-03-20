from flask import Flask, render_template_string
import subprocess

app = Flask(__name__)

# --- Logika AppleScriptu ---
def show_mac_alert():
    """Vytvoří vizuální popup okno na macOS."""
    # Text, který se zobrazí
    title = "Mobilní Ovladač"
    message = "Spojení potvrzeno! Tvůj telefon právě ovládl Mac."
    
    # AppleScript příkaz
    ascript = f'display dialog "{message}" with title "{title}" buttons {{"Super!"}} default button "Super!" with icon note'
    
    # Spuštění AppleScriptu přes terminal příkaz 'osascript'
    subprocess.run(["osascript", "-e", ascript])

# --- Routy Flasku ---

# HTML šablona přímo v kódu (pro jednoduchost MVP)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PC Control</title>
    <style>
        body { font-family: sans-serif; text-align: center; padding: 50px; background-color: #f0f0f0; }
        .btn { 
            padding: 20px 40px; font-size: 22px; cursor: pointer; 
            background-color: #007AFF; color: white; border: none; 
            border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: background-color 0.2s;
        }
        .btn:active { background-color: #0056b3; transform: scale(0.98); }
    </style>
</head>
<body>
    <h1>Mac Ovladač v2</h1>
    <p>Stiskni tlačítko níže a sleduj obrazovku Macu.</p>
    <button class="btn" onclick="testConnection()">POTVRDIT SPOJENÍ VIZUÁLNĚ</button>

    <script>
        function testConnection() {
            // Pošleme požadavek na backend bez načítání nové stránky
            fetch('/api/test_visual')
                .then(response => {
                    if (response.ok) {
                        alert("Příkaz odeslán na Mac!");
                    } else {
                        alert("Chyba při komunikaci se serverem.");
                    }
                });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Zobrazí ovládací stránku na mobilu."""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/test_visual')
def api_test_visual():
    """API endpoint, který telefon zavolá."""
    print("--> Telefon přijal požadavek na vizuální test!")
    show_mac_alert()
    return "OK", 200

if __name__ == '__main__':
    # Spustíme na portu 8080, host 0.0.0.0 pro přístup zvenčí
    print("Server startuje...")
    print("Zkontroluj svou IP adresu pomocí 'ipconfig getifaddr en0'")
    app.run(host='0.0.0.0', port=8080, debug=True)