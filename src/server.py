from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import os

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        # Разбираем путь
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        # Маршрутизация путей
        if path == "/" or path == "/index":
            filename = "index.html"
        elif path == "/category":
            filename = "category.html"
        elif path == "/contacts":
            filename = "contacts.html"
        elif path == "/catalog":
            filename = "catalog.html"
        else:
            self.send_error(404, "Страница не найдена")
            return

        # Проверяем существование файла
        if os.path.exists(filename):
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            # Чтение содержимого файла и отправка его клиенту
            with open(filename, "r", encoding="utf-8") as file:
                self.wfile.write(file.read().encode("utf-8"))
        else:
            self.send_error(404, "Файл не найден")

# Запуск сервера
if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print(f"Сервер запущен: http://{hostName}:{serverPort}")

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Сервер остановлен.")