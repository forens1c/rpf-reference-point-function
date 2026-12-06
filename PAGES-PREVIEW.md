# RPF GitHub Pages: Werkstattvorschau

Diese Ergänzung ändert den Python-Kern, die vorhandenen Verträge und die archivierte Spezifikation nicht. Sie enthält eine statische Seite ohne externe Assets oder JavaScript. Das Experiment ist separat verpackt.

## Lokal prüfen

Vom Repo-Root aus:

```bash
python3 tools/check_rpf_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory website
```

Danach im Browser auf demselben Rechner `http://127.0.0.1:8000/` aufrufen. Das Layout ist responsiv; lange Terminalzeilen scrollen innerhalb ihrer Box.

## Erst nach Freigabe veröffentlichen

1. Die Dateien in einem Doku-Branch prüfen; danach den Doku-PR mergen. Repo-Kern und Spezifikationen bleiben unverändert.
2. Unter **Settings → Pages → Source** einmal **GitHub Actions** wählen. Dann unter **Actions → RPF documentation Pages** den Workflow manuell auf `main` starten. Ein Push allein veröffentlicht nichts.
3. Die ausgegebene Pages-Adresse öffnen und die drei Seiten, Downloads und `sitemap.xml` prüfen. Die vorbereitete Adresse ist `https://forens1c.github.io/rpf-reference-point-function/`. Bei einer abweichenden Adresse die drei Canonicals und die XML-Sitemap anpassen.
4. In der [Google Search Console](https://support.google.com/webmasters/answer/9008080) eine URL-Präfix-Property für die vollständige Pages-Adresse anlegen. Die von Google gelieferte HTML-Verifizierungsdatei unverändert in `website/` legen, erneut bereitstellen und dann in der Search Console verifizieren. Unter **Sitemaps** `sitemap.xml` einreichen. Optional in [Bing Webmaster Tools](https://www.bing.com/webmasters/) separat verifizieren bzw. eine verfügbare Importoption nutzen.
5. Veröffentlichte Pages-Adresse als Website des Repos eintragen. Das Einreichen garantiert weder Indexierung noch eine bestimmte Position.

Es sind noch keine Konten verbunden, keine Verifizierungsdateien eingetragen und keine Pages-Einstellungen oder Suchmaschinen-Properties geändert worden.
