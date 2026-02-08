from flask import Flask, render_template, jsonify
import os

app = Flask(__name__, static_folder='static')

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Minimal Web App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 0;
                padding: 20px;
                background-color: #f0f0f0;
                text-align: center;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #333;
            }
            .api-response {
                margin-top: 20px;
                padding: 15px;
                background-color: #e7f3ff;
                border-radius: 5px;
            }
            button {
                padding: 10px 20px;
                font-size: 16px;
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }
            button:hover {
                background-color: #0056b3;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Welcome to Minimal Web App</h1>
            <p>This is a simple web application created by Ammara Dawood.</p>
            
            <button onclick="fetchData()">Get Data from Backend</button>
            
            <div id="response" class="api-response" style="display:none;"></div>
        </div>

        <script>
            function fetchData() {
                fetch('/api/data')
                    .then(response => response.json())
                    .then(data => {
                        document.getElementById('response').innerHTML = '<h3>Backend Response:</h3><p>' + data.message + '</p>';
                        document.getElementById('response').style.display = 'block';
                    })
                    .catch(error => {
                        console.error('Error:', error);
                        document.getElementById('response').innerHTML = '<p>Error fetching data</p>';
                        document.getElementById('response').style.display = 'block';
                    });
            }
        </script>
    </body>
    </html>
    '''

@app.route('/api/data')
def api_data():
    return jsonify({
        'message': 'Hello from the Python Flask backend! This is a minimal web application created by Ammara Dawood.',
        'timestamp': __import__('datetime').datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)