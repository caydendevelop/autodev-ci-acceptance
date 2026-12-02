"""Minimal backend response callable for an offline CI smoke test."""


def app(environ, start_response):
    healthy = environ.get("PATH_INFO") == "/health"
    start_response("200 OK" if healthy else "404 Not Found", [("Content-Type", "text/plain")])
    return [b"ok\n" if healthy else b"not found\n"]
