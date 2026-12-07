"""Een kleine webserver om HTTP zichtbaar te maken.

Start met:   uv run python http_lab.py
Open dan:    http://127.0.0.1:8095/

Elke aanvraag wordt in de terminal afgedrukt: de methode, het pad, de headers, en bij een POST
ook de body. Het antwoord wordt ook afgedrukt, met de statuscode en de headers.

Dit is geen nette server. Het is een leerinstrument: alles staat in één bestand en er wordt
niets verstopt.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import html

PAGINA = """<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>HTTP-lab</title>
  <style>
    body {{ font-family: system-ui, sans-serif; max-width: 40rem; margin: 24px auto; padding: 0 16px; line-height: 1.6; }}
    code {{ background: #f0f0f0; padding: 1px 4px; border-radius: 3px; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 12px; }}
    th, td {{ border: 1px solid #ccc; padding: 6px 10px; text-align: left; }}
    th {{ background: #f4f4f4; }}
    .post {{ color: #b34; }}
  </style>
</head>
<body>
  <h1>HTTP-lab</h1>
  <p>Alles wat je hier klikt, komt in je terminal te staan. Kijk mee terwijl je klikt.</p>

  <h2>1. Een gewone pagina opvragen</h2>
  <p>Je bent hier nu. In je terminal zie je een <code>GET /</code>.</p>

  <h2>2. Een adres dat niet bestaat</h2>
  <p><a href="/bestaat-niet">Naar /bestaat-niet</a> geeft een 404.</p>

  <h2>3. Iets doen dat niet mag</h2>
  <p><a href="/verboden">Naar /verboden</a> geeft een 403.</p>

  <h2>4. Een adres dat stukloopt</h2>
  <p><a href="/kapot">Naar /kapot</a> geeft een 500.</p>

  <h2>5. Een doorverwijzing</h2>
  <p><a href="/oud">Naar /oud</a> verwijst door naar deze pagina, met een 302. Kijk in je
  terminal naar de <code>Location</code>-header.</p>

  <h2>6. Een formulier met POST</h2>
  <p>Dit formulier verstuurt je naam in de <em>body</em> van de aanvraag, niet in het adres.
  Vergelijk met de link hierboven, waar alles in het pad staat.</p>
  <form method="post" action="/groet">
    <label for="naam">Je naam</label>
    <input type="text" id="naam" name="naam" required>
    <button type="submit" class="post">Verstuur met POST</button>
  </form>

  <h2>7. Hetzelfde met GET</h2>
  <p>Zelfde veld, andere methode. Let op wat er in je adresbalk gebeurt:</p>
  <form method="get" action="/groet">
    <label for="naam2">Je naam</label>
    <input type="text" id="naam2" name="naam" required>
    <button type="submit">Verstuur met GET</button>
  </form>
</body>
</html>
"""


class Lab(BaseHTTPRequestHandler):
    # ------------------------------------------------------------------ hulpjes

    def toon_aanvraag(self, body: bytes = b"") -> None:
        print()
        print("=" * 72)
        print(f">>> {self.command} {self.path}")
        for naam, waarde in self.headers.items():
            print(f"    {naam}: {waarde}")
        if body:
            print(f"    --- body ({len(body)} bytes) ---")
            print(f"    {body.decode('utf-8', 'replace')}")
        print("=" * 72)

    def stuur(self, code: int, tekst: str, inhoudstype: str = "text/html; charset=utf-8",
              extra: dict | None = None) -> None:
        body = tekst.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", inhoudstype)
        self.send_header("Content-Length", str(len(body)))
        for naam, waarde in (extra or {}).items():
            self.send_header(naam, waarde)
        self.end_headers()
        self.wfile.write(body)
        print(f"<<< {code} ({len(body)} bytes)")

    # ------------------------------------------------------------------ paden

    def do_GET(self) -> None:
        self.toon_aanvraag()
        pad = urlparse(self.path).path

        if pad == "/":
            self.stuur(200, PAGINA)
        elif pad == "/oud":
            self.stuur(302, "", extra={"Location": "/"})
        elif pad == "/verboden":
            self.stuur(403, "<h1>403</h1><p>Je mag dit niet zien. De server weet wie je bent en "
                            "weigert.</p>")
        elif pad == "/kapot":
            # Een echte fout in de server, zoals er elke dag een gebeurt.
            try:
                1 / 0
            except ZeroDivisionError:
                self.stuur(500, "<h1>500</h1><p>Er ging iets mis aan de kant van de server. "
                                "Jij kan hier niets aan doen.</p>")
        elif pad == "/groet":
            query = parse_qs(urlparse(self.path).query)
            naam = query.get("naam", [""])[0]
            self.stuur(200, f"<h1>Dag {html.escape(naam)}</h1>"
                            f"<p>Je naam stond in het adres: <code>{html.escape(self.path)}</code></p>"
                            f"<p><a href='/'>Terug</a></p>")
        else:
            self.stuur(404, "<h1>404</h1><p>Deze pagina bestaat niet. Kijk in je terminal wat er "
                            "gevraagd werd.</p>")

    def do_POST(self) -> None:
        lengte = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(lengte) if lengte else b""
        self.toon_aanvraag(body)

        pad = urlparse(self.path).path
        if pad == "/groet":
            velden = parse_qs(body.decode("utf-8", "replace"))
            naam = velden.get("naam", [""])[0]
            self.stuur(200, f"<h1>Dag {html.escape(naam)}</h1>"
                            f"<p>Dit keer stond je naam <strong>niet</strong> in het adres maar in "
                            f"de body. Kijk in je terminal, en dan in je adresbalk.</p>"
                            f"<p><a href='/'>Terug</a></p>")
        else:
            self.stuur(405, "<h1>405</h1><p>Deze methode mag hier niet.</p>")


if __name__ == "__main__":
    print("HTTP-lab draait op http://127.0.0.1:8095/  (stop met Ctrl+C)")
    print("Elke aanvraag verschijnt hieronder, met de headers en de body.")
    HTTPServer(("127.0.0.1", 8095), Lab).serve_forever()
