# sicherung.ps1 (Kapitel 17)
# Pfad C:\paperless durch deinen Paperless-Ordner ersetzen.
Set-Location "C:\paperless"
docker compose exec -T webserver `
  document_exporter ../export/ordner `
  -p -d --no-progress-bar
