from config import bot
from handlers import register_handlers
import threading
import os
import signal
from http.server import HTTPServer, BaseHTTPRequestHandler

register_handlers()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_web, daemon=True).start()

bot.remove_webhook()
print("✅ Бот запущен!")
bot.infinity_polling(timeout=10, long_polling_timeout=5)
