"""Een server die headers, cookies en caching zichtbaar maakt.

Start met:   uv run python header_lab.py
Open dan:    http://127.0.0.1:8096/

Elke demo is een eigen pad, zodat je kan zien wat één header doet. De terminal toont elke
aanvraag met alle headers, inclusief de cookies die de browser meestuurt.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from http.cookies import SimpleCookie
from datetime import datetime, timezone
from email.utils import format_datetime
import html

STIJL = """<style>
  body { font-family: system-ui, sans-serif; max-width: 42rem; margin: 24px auto; padding: 0 16px; line-height: 1.6; }
  code { background: #f0f0f0; padding: 1px 4px; border-radius: 3px; }
  .kader { border-left: 4px solid #1a4d7a; background: #eef3f8; padding: 8px 16px; margin: 16px 0; }
  table { border-collapse: collapse; width: 100%; margin-top: 8px; }
  th, td { border: 1px solid #ccc; padding: 6px 10px; text-align: left; font-size: 0.95rem; }
  th { background: #f4f4f4; }
</style>"""


def pagina(titel: str, inhoud: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titel}</title>
  {STIJL}
</head>
<body>
  <p><a href="/">&larr; terug naar het overzicht</a></p>
  <h1>{titel}</h1>
  {inhoud}
</body>
</html>
"""


OVERZICHT = pagina("Header-lab", """
<p>Elke link hieronder laat één ding zien. Houd je terminal in het oog: daar staat elke aanvraag
met alle headers, en daar zie je de cookies die je browser meestuurt.</p>

<h2>Headers</h2>
<ul>
  <li><a href="/taal">/taal</a>: de server leest je <code>Accept-Language</code></li>
  <li><a href="/wie-ben-ik">/wie-ben-ik</a>: de server leest je <code>User-Agent</code></li>
  <li><a href="/eigen-header">/eigen-header</a>: een eigen header in het antwoord</li>
</ul>

<h2>Cookies</h2>
<ul>
  <li><a href="/cookie/zet">/cookie/zet</a>: een cookie plaatsen</li>
  <li><a href="/cookie/lees">/cookie/lees</a>: de cookie teruglezen</li>
  <li><a href="/cookie/wis">/cookie/wis</a>: de cookie verwijderen</li>
  <li><a href="/cookie/http-only">/cookie/http-only</a>: een cookie die JavaScript niet kan lezen</li>
</ul>

<h2>Caching</h2>
<ul>
  <li><a href="/cache/geen">/cache/geen</a>: nooit bewaren</li>
  <li><a href="/cache/kort">/cache/kort</a>: tien seconden bewaren</li>
  <li><a href="/cache/lang">/cache/lang</a>: een jaar bewaren</li>
  <li><a href="/cache/vers">/cache/vers</a>: bewaren, maar eerst vragen of het nog klopt</li>
</ul>
""")


class Lab(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        # De standaardregel is te druk; we drukken zelf af wat we willen zien.
        pass

    def toon(self) -> None:
        print()
        print("=" * 72)
        print(f">>> {self.command} {self.path}")
        for naam, waarde in self.headers.items():
            print(f"    {naam}: {waarde}")
        print("=" * 72)

    def stuur(self, code: int, tekst: str, extra: dict | None = None) -> None:
        body = tekst.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        for naam, waarde in (extra or {}).items():
            self.send_header(naam, waarde)
        self.end_headers()
        self.wfile.write(body)
        if extra:
            print("<<< extra responseheaders:")
            for naam, waarde in extra.items():
                print(f"    {naam}: {waarde}")
        print(f"<<< {code}")

    def do_GET(self) -> None:
        self.toon()
        pad = self.path.split("?")[0]

        if pad == "/":
            self.stuur(200, OVERZICHT)

        # ---------------------------------------------------------- headers
        elif pad == "/taal":
            talen = self.headers.get("Accept-Language", "(niet meegestuurd)")
            self.stuur(200, pagina("Jouw taal", f"""
              <p>Je browser stuurde deze header mee:</p>
              <div class="kader"><code>Accept-Language: {html.escape(talen)}</code></div>
              <p>De <code>q=</code> is een voorkeursgewicht tussen 0 en 1. Een server kan hiermee
              beslissen in welke taal hij antwoordt, zonder dat de gebruiker iets hoeft te kiezen.</p>
            """))

        elif pad == "/wie-ben-ik":
            agent = self.headers.get("User-Agent", "(niet meegestuurd)")
            self.stuur(200, pagina("Jouw User-Agent", f"""
              <p>Je browser stuurde dit mee:</p>
              <div class="kader"><code>User-Agent: {html.escape(agent)}</code></div>
              <p>Hier ziet een server je browser en je besturingssysteem in. Dat is hoe een site
              weet dat je op een telefoon zit.</p>
              <p><strong>Belangrijk:</strong> dit is wat de browser <em>zegt</em> dat hij is. Het is
              geen bewijs. Elke aanvraag kan die header zelf verzinnen.</p>
            """))

        elif pad == "/eigen-header":
            self.stuur(200, pagina("Een eigen header", """
              <p>Deze pagina kwam terug met een header die ik zelf verzonnen heb:</p>
              <div class="kader"><code>X-Lab-Versie: 1.0</code></div>
              <p>Open het Network-paneel en klik deze aanvraag aan, dan zie je hem staan bij de
              responseheaders. Headers waarvan de naam met <code>X-</code> begint, zijn voor eigen
              gebruik.</p>
            """), extra={"X-Lab-Versie": "1.0"})

        # ---------------------------------------------------------- cookies
        elif pad == "/cookie/zet":
            self.stuur(200, pagina("Cookie geplaatst", """
              <p>De server heeft een cookie geplaatst met deze header:</p>
              <div class="kader"><code>Set-Cookie: lab_bezoek=1; Path=/; Max-Age=3600</code></div>
              <p>Ga nu naar <a href="/cookie/lees">/cookie/lees</a>, en kijk in je terminal:
              de browser stuurt de cookie nu bij elke aanvraag mee.</p>
            """), extra={"Set-Cookie": "lab_bezoek=1; Path=/; Max-Age=3600"})

        elif pad == "/cookie/lees":
            rauw = self.headers.get("Cookie", "")
            koekjes = SimpleCookie()
            koekjes.load(rauw)
            if koekjes:
                rijen = "".join(
                    f"<tr><td><code>{html.escape(k)}</code></td><td><code>{html.escape(m.value)}</code></td></tr>"
                    for k, m in koekjes.items()
                )
                inhoud = f"""
                  <p>Dit stuurde je browser mee:</p>
                  <div class="kader"><code>Cookie: {html.escape(rauw)}</code></div>
                  <table><tr><th>naam</th><th>waarde</th></tr>{rijen}</table>
                """
            else:
                inhoud = """<p>Er kwam geen cookie mee. Ga eerst naar
                  <a href="/cookie/zet">/cookie/zet</a>.</p>"""
            self.stuur(200, pagina("Cookie gelezen", inhoud))

        elif pad == "/cookie/wis":
            self.stuur(200, pagina("Cookie verwijderd", """
              <p>Verwijderen doet de server door dezelfde cookie opnieuw te zetten, met een
              vervaldatum in het verleden:</p>
              <div class="kader"><code>Set-Cookie: lab_bezoek=; Path=/; Max-Age=0</code></div>
            """), extra={"Set-Cookie": "lab_bezoek=; Path=/; Max-Age=0"})

        elif pad == "/cookie/http-only":
            self.stuur(200, pagina("HttpOnly cookie", """
              <p>Deze cookie is geplaatst met <code>HttpOnly</code>:</p>
              <div class="kader"><code>Set-Cookie: lab_geheim=xyz; Path=/; HttpOnly</code></div>
              <p>Open de console en typ <code>document.cookie</code>. Je ziet de gewone cookie
              staan, maar <strong>niet</strong> deze. Dat is met opzet: een script kan hem niet
              lezen, en dus ook niet stelen.</p>
              <p>Open het Network-paneel en kijk bij de volgende aanvraag: daar staat hij wel bij de
              aanvraagheaders. De browser stuurt hem mee, JavaScript ziet hem niet.</p>
            """), extra={"Set-Cookie": "lab_geheim=xyz; Path=/; HttpOnly"})

        # ---------------------------------------------------------- caching
        elif pad.startswith("/cache/"):
            nu = format_datetime(datetime.now(timezone.utc), usegmt=True)
            soort = pad.rsplit("/", 1)[-1]
            kop = {
                "geen": ("no-store", "Deze pagina mag nergens bewaard worden. Elke keer opnieuw ophalen."),
                "kort": ("max-age=10", "Tien seconden bewaren. Herlaad binnen tien seconden en de browser vraagt niets aan de server."),
                "lang": ("max-age=31536000", "Een jaar bewaren. Dit doe je met afbeeldingen, lettertypes en stylesheets die nooit veranderen."),
                "vers": ("no-cache", "Bewaren mag, maar elke keer eerst aan de server vragen of het nog klopt."),
            }[soort]
            self.stuur(200, pagina(f"Cache: {soort}", f"""
              <p>Deze pagina kwam terug met:</p>
              <div class="kader"><code>Cache-Control: {kop[0]}</code></div>
              <p>{kop[1]}</p>
              <p>Open het Network-paneel en herlaad deze pagina een paar keer. Kijk naar de kolom
              <strong>Size</strong>: staat er <code>(memory cache)</code> of <code>(disk cache)</code>,
              dan is de aanvraag nooit bij de server geweest. Je terminal blijft dan stil.</p>
              <p>Nu: <code>{html.escape(nu)}</code></p>
            """), extra={"Cache-Control": kop[0]})

        else:
            self.stuur(404, pagina("404", "<p>Deze pagina bestaat niet.</p>"))


if __name__ == "__main__":
    print("Header-lab draait op http://127.0.0.1:8096/  (stop met Ctrl+C)")
    print("Elke aanvraag verschijnt hieronder, met alle headers en cookies.")
    HTTPServer(("127.0.0.1", 8096), Lab).serve_forever()
