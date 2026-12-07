"""Een minimale webserver die toont wat de browser écht vraagt.

Start met:  uv run python tiny_server.py
Open dan:   http://127.0.0.1:8080/
Elke aanvraag van de browser komt in de terminal te staan: de methode, het pad en de
headers. Dat is alles wat een webserver in de basis doet: een vraag lezen, een antwoord
terugsturen.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer

PAGINA = """<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <title>Een eigen server</title>
</head>
<body>
  <h1>Deze pagina komt van je eigen server</h1>
  <p>Er staat geen bestand op schijf. De server maakt deze html bij elke aanvraag opnieuw.</p>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        print()
        print("=" * 70)
        print(f"De browser vraagt: {self.command} {self.path}")
        print("Headers die de browser meestuurt:")
        for naam, waarde in self.headers.items():
            print(f"   {naam}: {waarde}")
        print("=" * 70)

        if self.path == "/":
            self.antwoord(200, PAGINA)
        elif self.path == "/weg":
            self.antwoord(404, "<h1>404</h1><p>Deze pagina bestaat niet.</p>")
        else:
            self.antwoord(404, "<h1>404</h1><p>Deze pagina bestaat niet.</p>")

    def antwoord(self, code: int, html: str) -> None:
        body = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Server draait op http://127.0.0.1:8080/  (stop met Ctrl+C)")
    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
