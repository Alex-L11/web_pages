from http.server import BaseHTTPRequestHandler, HTTPServer


hostName = 'localhost'
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    """Специальный класс, который отвечает за обработку входящих запросов от клиентов"""


    def do_GET(self):
        """Метод для обработки входящих GET-запросов"""
        if self.path == '/css/bootstrap.min.css':
            with open("css/bootstrap.min.css", "r", encoding="utf-8") as file:
                css = file.read()

            self.send_response(200)  # Отправка кода ответа
            self.send_header('Content-type', 'text/css')  # Отправка типов данных, который будет передаваться
            self.end_headers()  # Завершение формирования заголовков ответа
            self.wfile.write(css.encode('utf-8'))  # Тело ответа
            return

        if self.path == '/image.jpg':
            with open("image.jpg", 'rb') as file:
                img = file.read()
            self.send_response(200)  # Отправка кода ответа
            self.send_header('Content-type', 'image/jpeg')  # Отправка типов данных, который будет передаваться
            self.end_headers()  # Завершение формирования заголовков ответа
            self.wfile.write(img)  # Тело ответа
            return

        with open("contacts.html", 'r', encoding='utf-8') as file:
            html = file.read()

        self.send_response(200)     #  Отправка кода ответа
        self.send_header('Content-type', 'text/html')    # Отправка типов данных, который будет передаваться
        self.end_headers()  #  Завершение формирования заголовков ответа
        self.wfile.write(html.encode('utf-8'))  # Тело ответа

    def do_POST(self):
        """Метод для обработки входящих POST-запросов"""
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        print(body)
        self.send_response(200)
        self.end_headers()


if __name__ == '__main__':
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        #  Старт веб-сервера в бесконесном цикле прслушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server closed")