from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
from datetime import datetime
import os

class ContactFormHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.path = '/index.html'
        
        try:
            file_path = self.path[1:]  # Remove leading slash
            if os.path.exists(file_path):
                with open(file_path, 'rb') as file:
                    content = file.read()
                
                # Set content type based on file extension
                if file_path.endswith('.html'):
                    content_type = 'text/html'
                elif file_path.endswith('.css'):
                    content_type = 'text/css'
                elif file_path.endswith('.js'):
                    content_type = 'application/javascript'
                elif file_path.endswith('.pdf'):
                    content_type = 'application/pdf'
                elif file_path.endswith('.jpg') or file_path.endswith('.jpeg'):
                    content_type = 'image/jpeg'
                elif file_path.endswith('.png'):
                    content_type = 'image/png'
                elif file_path.endswith('.svg'):
                    content_type = 'image/svg+xml'
                else:
                    content_type = 'text/plain'
                
                self.send_response(200)
                self.send_header('Content-type', content_type)
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_error(404)
        except Exception as e:
            self.send_error(500)
    
    def do_POST(self):
        if self.path == '/contact':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                
                # Parse form data
                form_data = urllib.parse.parse_qs(post_data.decode('utf-8'))
                
                # Extract form fields
                contact_data = {
                    'name': form_data.get('name', [''])[0],
                    'email': form_data.get('email', [''])[0],
                    'subject': form_data.get('subject', [''])[0],
                    'message': form_data.get('message', [''])[0],
                    'timestamp': datetime.now().isoformat()
                }
                
                # Save to file (in a real application, you'd use a database)
                with open('contact_submissions.json', 'a') as f:
                    f.write(json.dumps(contact_data) + '\n')
                
                # Send success response
                response = {
                    'status': 'success',
                    'message': 'Thank you for your message! I will get back to you soon.'
                }
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
                print(f"New contact form submission from {contact_data['name']} ({contact_data['email']})")
                
            except Exception as e:
                error_response = {
                    'status': 'error',
                    'message': 'Sorry, there was an error processing your message. Please try again.'
                }
                
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(error_response).encode())
        else:
            self.send_error(404)
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, ContactFormHandler)
    print(f"Server running on http://localhost:{port}")
    print("Contact form submissions will be saved to contact_submissions.json")
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()

   
   
   
   
   
   
        