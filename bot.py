from config import bot
from handlers import register_handlers
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

register_handlers()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def run_web():
    HTTPServer(("0.0.0.0", 10000), Handler).serve_forever()

threading.Thread(target=run_web, daemon=True).start()

print("✅ Бот запущен!")
bot.infinity_polling()
