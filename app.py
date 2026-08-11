import os
from flask import Flask, render_template, request, redirect, url_for
from database import init_db, get_all_networks, add_network, delete_network

app = Flask(__name__)

init_db()

@app.route('/')
def index():
    networks = get_all_networks()
    return render_template('index.html', networks=networks)

@app.route('/add', methods=['POST'])
def add():
    ssid = request.form.get('ssid')
    security = request.form.get('security')
    password = request.form.get('password')
    if ssid and password:
        add_network(ssid, security, password)
    return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    delete_network(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
