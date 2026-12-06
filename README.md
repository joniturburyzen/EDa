# EDa

Herramienta web de criptografía y análisis de codificaciones. 100% local — nada sale de tu máquina salvo los lookups de hash que tú dispares.

![EDa](edcode_final.png)

## Qué hace

| Pestaña | Función |
|---------|---------|
| 🔄 Codificar/Decodificar | Base64, Hex, URL, Morse, Gzip, HTML entities… detección automática y encadenado de capas |
| 🔑 Cifrar/Descifrar | AES-GCM / CBC / CTR con contraseña, PBKDF2, salt+nonce automático |
| 🎫 JWT | Decodifica header/payload/firma, vigencia, alg débil (none, HS256…) |
| 🔓 Sin contraseña | Crackea hashes (MD5, NTLM, SHA-1, SHA-256, MySQL4, MD5-Crypt, $NT$) y blobs AES con wordlist |

## Uso rápido

**Opción A — doble clic**
```
EDa.bat
```
Abre `eda.html` directamente en el navegador. No necesita servidor; las pestañas 1–3 funcionan sin él.

**Opción B — con servidor** (pestaña "Sin contraseña" → wordlists grandes)
```bash
python edcode_server.py          # puerto 11436 por defecto
python edcode_server.py 8080     # puerto custom
```
Luego abre `http://localhost:11436/eda.html`.

El servidor solo expone:
- `/wl/top1m` — `_top1M.txt` incluida en el repo
- `/wl/rockyou`, `/wl/100k`, `/wl/darkweb10k`, `/wl/10k` — de tu instalación de SecLists en WSL/Kali

## Wordlists incluidas

- `_top1M.txt` — top 1M contraseñas comunes (uso directo desde la pestaña 4)

Puedes añadir las tuyas: en la pestaña 4 → botón 📂 para cargar cualquier `.txt/.dic/.lst`.

## Requisitos

- Navegador moderno (Chrome/Firefox/Edge)
- Python 3 (solo si usas el servidor para wordlists externas)
- SecLists en WSL/Kali (opcional, para rockyou y similares)
