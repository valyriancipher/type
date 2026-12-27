import os, sys, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webview
def resource_dir():
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, "web")
    return os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args): pass
def main():
    handler = functools.partial(QuietHandler, directory=resource_dir())
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    webview.create_window("ValyrianType — Thocky Mechanical Typing Arena", url=f"http://127.0.0.1:{server.server_address[1]}/index.html", width=1280, height=820, min_size=(900, 620), background_color="#050A08")
    try: webview.start(gui="edgechromium", private_mode=False)
    finally: server.shutdown()
if __name__ == "__main__": main()
