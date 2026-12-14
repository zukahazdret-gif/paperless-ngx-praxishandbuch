"""Buchbeispiel: Paperless-ngx per Python (requests).
Laedt ein PDF hoch, wartet auf die Verarbeitung, setzt
ein Zusatzfeld und laedt das Ergebnis wieder herunter.
Token aus der Umgebungsvariable PAPERLESS_TOKEN."""
import os
import sys
import time

import requests

URL = os.environ.get("PAPERLESS_URL", "http://localhost:8010")
s = requests.Session()
s.headers["Authorization"] = "Token " + os.environ["PAPERLESS_TOKEN"]
s.headers["Accept"] = "application/json; version=10"


def hochladen(pfad, **felder):
    with open(pfad, "rb") as f:
        r = s.post(f"{URL}/api/documents/post_document/",
                   files={"document": f}, data=felder)
    r.raise_for_status()
    return r.json()  # Aufgaben-ID (UUID)


def warten(task_id, max_sek=120):
    ende = time.time() + max_sek
    while time.time() < ende:
        r = s.get(f"{URL}/api/tasks/",
                  params={"task_id": task_id})
        t = r.json()["results"][0]
        if t["status"] == "success":
            return t["result_data"]["document_id"]
        if t["status"] == "failure":
            raise RuntimeError(t["result_data"])
        time.sleep(2)
    raise TimeoutError(task_id)


def feld_id(name):
    r = s.get(f"{URL}/api/custom_fields/",
              params={"name__iexact": name})
    return r.json()["results"][0]["id"]


def feld_setzen(doc, name, wert):
    # PATCH ersetzt die GANZE Liste custom_fields:
    # vorhandene Felder lesen, Wert aendern, alles senden
    fid = feld_id(name)
    d = s.get(f"{URL}/api/documents/{doc}/").json()
    felder = [f for f in d["custom_fields"]
              if f["field"] != fid]
    felder.append({"field": fid, "value": wert})
    r = s.patch(f"{URL}/api/documents/{doc}/",
                json={"custom_fields": felder})
    r.raise_for_status()


if __name__ == "__main__":
    t0 = time.time()
    tid = hochladen(sys.argv[1],
                    title="Rechnung (Python)")
    doc = warten(tid)
    print(f"Dokument {doc} fertig nach "
          f"{time.time() - t0:.1f} s")
    # Waehrungsfeld: Format "EUR159.34"
    feld_setzen(doc, "Betrag", sys.argv[2])
    d = s.get(f"{URL}/api/documents/{doc}/").json()
    print("Titel:", d["title"], "| Felder:",
          d["custom_fields"])
    pdf = s.get(f"{URL}/api/documents/{doc}/download/")
    with open(f"dokument_{doc}.pdf", "wb") as f:
        f.write(pdf.content)
    print("gespeichert:", f"dokument_{doc}.pdf",
          len(pdf.content), "Bytes")
