import sqlite3

DB_NAME = "wifi_database.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wifi_networks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ssid TEXT NOT NULL,
            security TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM wifi_networks")
    if cursor.fetchone()[0] == 0:
        default_networks = [
            ("MinhaCasa_5G", "WPA2-PSK", "senha_super_segura_123"),
            ("Visitantes_Empresa", "WPA2-PSK", "welcome_2026"),
            ("Cafe_Wifi_Gratis", "Aberta", "[Sem Senha]"),
            ("iPhone de Lucas", "WPA3-PSK", "hotspot_password"),
            ("Rede_Vizinho_Proibida", "WPA2-PSK", "admin1234")
        ]
        cursor.executemany("INSERT INTO wifi_networks (ssid, security, password) VALUES (?, ?, ?)", default_networks)
        conn.commit()
    conn.close()

def get_all_networks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, ssid, security, password FROM wifi_networks ORDER BY id DESC")
    networks = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return networks

def add_network(ssid, security, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO wifi_networks (ssid, security, password) VALUES (?, ?, ?)", (ssid, security, password))
    conn.commit()
    conn.close()

def delete_network(network_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM wifi_networks WHERE id = ?", (network_id,))
    conn.commit()
    conn.close()
