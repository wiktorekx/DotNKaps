import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import rpicontr

with open('index.html') as fh:
    index_data = fh.read()

class HttpHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        match self.path:
            case '/':
                self.send_response(200)
                self.send_header('Content-Length', str(len(index_data)))
                self.__send(index_data.encode('UTF-8'))
            case _:
                self.send_response(404)
                self.__send()

    def do_POST(self):
        match self.path:
            case '/':
                self.__handle_post()
            case _:
                self.send_response(404)
                self.__send()

    def __send(self, data=None):
        self.end_headers()
        if data is not None:
            self.wfile.write(data)

    def __read_json(self):
        return json.loads(self.rfile.read(int(self.headers.get('Content-Length'))).decode('UTF-8'))

    def __handle_post(self):
        body = self.__read_json()
        result = None
        match body['action']:
            case 'heater':
                if 'value' in body:
                    rpicontr.setHeater(body['value'])
                else:
                    result = rpicontr.heater
            case 'fan_motor_speed':
                if 'value' in body:
                    rpicontr.setFanMotorSpeed(body['value'])
                else:
                    result = rpicontr.fan_motor_speed
            case 'servo_angle':
                if 'value' in body:
                    rpicontr.setServoAngle(body['value'])
                else:
                    result = rpicontr.servo_angle
        self.send_response(200)
        if result is not None:
            self.__send(json.dumps({ 'value': result }).encode('UTF-8'))
        else:
            self.__send()

rpicontr.init_peripheries()
HTTPServer(('', 80), HttpHandler).serve_forever()
