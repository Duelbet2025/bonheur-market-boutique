from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import sqlite3
import os
import webbrowser
import threading
import time

class MissionHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/missions':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            conn = sqlite3.connect('missions.db')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM missions ORDER BY estimated_pay DESC")
            rows = cursor.fetchall()
            conn.close()
            
            missions = []
            for row in rows:
                missions.append({
                    'id': row[0], 'title': row[1], 'platform': row[2],
                    'estimated_pay': row[3], 'currency': row[4],
                    'duration': row[5], 'skills': row[6],
                    'description': row[7], 'client_rating': row[8],
                    'location': row[9], 'url': row[10]
                })
            
            total_value = sum(m['estimated_pay'] for m in missions)
            stats = {
                'total': len(missions),
                'total_value': total_value,
                'avg_pay': total_value / len(missions) if missions else 0
            }
            
            response = json.dumps({'missions': missions, 'stats': stats})
            self.wfile.write(response.encode())
        else:
            super().do_GET()

def run_server():
    port = 5000
    server = HTTPServer(('localhost', port), MissionHandler)
    print(f"🚀 Serveur lancé sur http://localhost:{port}")
    webbrowser.open(f'http://localhost:{port}')
    server.serve_forever()

if __name__ == '__main__':
    run_server()