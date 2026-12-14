"""Kleiner Test-Empfaenger fuer Paperless-Webhooks.

Start:  python -I webhook_empfaenger.py      (lauscht auf 127.0.0.1:8099)
Paperless erreicht ihn aus dem Container als
        http://host.docker.internal:8099/paperless
Jede Anfrage wird angezeigt und in webhook_eingang.log geschrieben.
"""
import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

LOG = Path(__file__).with_name("webhook_eingang.log")


class Empfaenger(BaseHTTPRequestHandler):
    def do_POST(self):
        laenge = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(laenge)
        art = self.headers.get("Content-Type", "")
        text = body[:2000].decode("utf-8", "replace") if "multipart" not in art \
            else f"<multipart, {laenge} Bytes>"
        eintrag = {"zeit": datetime.now().isoformat(timespec="seconds"),
                   "pfad": self.path, "content_type": art,
                   "laenge": laenge, "inhalt": text}
        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(eintrag, ensure_ascii=False) + "\n")
        print(eintrag, flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    do_PUT = do_POST

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print("Webhook-Empfaenger laeuft auf http://127.0.0.1:8099", flush=True)
    HTTPServer(("127.0.0.1", 8099), Empfaenger).serve_forever()
