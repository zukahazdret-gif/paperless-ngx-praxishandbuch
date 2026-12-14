"""Belege eines Zeitraums fuer die Steuerberatung.
Aufruf: python belege_export.py VON BIS TYP-ID ZIEL"""
import csv
import os
import sys
import requests

URL = os.environ.get("PAPERLESS_URL",
                     "http://localhost:8010")
s = requests.Session()
s.headers["Authorization"] = (
    "Token " + os.environ["PAPERLESS_TOKEN"])
s.headers["Accept"] = "application/json; version=10"

von, bis, typ, ziel = sys.argv[1:5]
os.makedirs(ziel, exist_ok=True)

# ID des Zusatzfelds "Betrag" nachschlagen
r = s.get(f"{URL}/api/custom_fields/",
          params={"name__iexact": "Betrag"})
betrag_id = r.json()["results"][0]["id"]

r = s.get(f"{URL}/api/documents/", params={
    "query": f"created:[{von} to {bis}]",
    "document_type__id": typ,
    "fields": "id,title,created,custom_fields",
    "page_size": 100})
r.raise_for_status()
treffer = r.json()["results"]

with open(os.path.join(ziel, "liste.csv"), "w",
          newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Datum", "Titel", "Waehrung",
                "Betrag", "Datei"])
    for d in sorted(treffer, key=lambda d: d["created"]):
        roh = next((c["value"] for c in
                    d["custom_fields"]
                    if c["field"] == betrag_id), None)
        roh = roh or ""          # z. B. "EUR159.34"
        datei = f"{d['created']}_{d['id']}.pdf"
        pdf = s.get(
            f"{URL}/api/documents/{d['id']}/download/",
            params={"original": "true"})
        pdf.raise_for_status()
        with open(os.path.join(ziel, datei), "wb") as p:
            p.write(pdf.content)
        w.writerow([d["created"], d["title"], roh[:3],
                    roh[3:].replace(".", ","), datei])
print(len(treffer), "Belege nach", ziel)
