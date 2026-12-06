import os, sys
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path

WSL_DISTRO = "kali-linux"

WORDLISTS = {
    "top1m":       Path(__file__).parent / "_top1M.txt",
    "rockyou":     Path(f"//wsl$/{WSL_DISTRO}/usr/share/wordlists/rockyou.txt"),
    "100k":        Path(f"//wsl$/{WSL_DISTRO}/usr/share/seclists/Passwords/Common-Credentials/100k-most-used-passwords-NCSC.txt"),
    "darkweb10k":  Path(f"//wsl$/{WSL_DISTRO}/usr/share/seclists/Passwords/Common-Credentials/darkweb2017_top-10000.txt"),
    "10k":         Path(f"//wsl$/{WSL_DISTRO}/usr/share/seclists/Passwords/Common-Credentials/10k-most-common.txt"),
}

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/wl/"):
            name = self.path[4:].strip("/").split("?")[0]
            wl_path = WORDLISTS.get(name)
            if wl_path and wl_path.exists():
                size = wl_path.stat().st_size
                self.send_response(200)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.send_header("Content-Length", str(size))
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                with open(wl_path, "rb") as f:
                    while True:
                        chunk = f.read(65536)
                        if not chunk:
                            break
                        self.wfile.write(chunk)
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"not found")
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        pass

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 11436
    os.chdir(Path(__file__).parent)
    server = HTTPServer(("127.0.0.1", port), Handler)
    server.serve_forever()
