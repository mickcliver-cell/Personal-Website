from http.server import BaseHTTPRequestHandler, HTTPServer


class WebsiteHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My First Website</title>
</head>
<body style="font-family: Arial, sans-serif; max-width: 700px; margin: 80px auto; padding: 0 24px; line-height: 1.6;">
  <h1>Hello, world!</h1>
  <p>This simple website is being served by Python.</p>
</body>
</html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), WebsiteHandler)
    print("Open http://localhost:8000 in your browser")
    server.serve_forever()
