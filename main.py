import os
import sys
import time

# Banco de dados simulado para o ambiente de nuvem (Codespaces)
MOCK_WIFI_DB = [
    {"ssid": "MinhaCasa_5G", "security": "WPA2-PSK", "password": "senha_super_segura_123"},
    {"ssid": "Visitantes_Empresa", "security": "WPA2-PSK", "password": "welcome_2026"},
    {"ssid": "Cafe_Wifi_Gratis", "security": "Aberta", "password": "[Sem Senha]"},
    {"ssid": "iPhone de Lucas", "security": "WPA3-PSK", "password": "hotspot_password"},
    {"ssid": "Rede_Vizinho_Proibida", "security": "WPA2-PSK", "password": "admin1234"},
]

def clear_screen():
    """Limpa o terminal (funciona em Linux/Codespaces e Windows)."""
    os.system('clear' if os.name != 'nt' else 'cls')

def simulate_scan():
    """Simula a varredura de redes Wi-Fi no ambiente do Codespaces."""
    print("🔍 Escaneando interfaces de rede no GitHub Codespaces...")
    print("ℹ️  [Ambiente de Nuvem Linux Detectado]")
    time.sleep(1)
    
    for i in range(1, 4):
        print(f"📡 Varrendo frequências 2.4GHz / 5GHz... ({i*33}%)")
        time.sleep(0.5)
    print("✅ Varredura concluída!\n")

def display_menu():
    """Exibe o menu no terminal."""
    print("=" * 50)
    print(" ☁️  VISUALIZADOR DE REDES WI-FI (GITHUB CODESPACES) ")
    print("=" * 50)
    
    for i, item in enumerate(MOCK_WIFI_DB, 1):
        print(f"  [{i:02d}] {item['ssid']} ({item['security']})")
        
    print("  [ A ] Exibir TODAS as redes e senhas")
    print("  [ C ] Cadastrar uma nova rede simulada")
    print("  [ 0 ] Sair")
    print("-" * 50)

def main():
    clear_screen()
    simulate_scan()
    
    while True:
        display_menu()
        choice = input("👉 Escolha uma opção: ").strip().lower()
        
        if choice == "0":
            print("\nEncerrando o programa... Até mais! 👋")
            break
            
        elif choice == "a":
            print("\n" + "=" * 50)
            print("  📋 RELATÓRIO COMPLETO DE SENHAS RECURSADAS")
            print("=" * 50)
            for item in MOCK_WIFI_DB:
                print(f"📶 Rede    : {item['ssid']}")
                print(f"🔒 Segurança: {item['security']}")
                print(f"🔑 Senha   : {item['password']}")
                print("-" * 50)
            input("\nPressione [ENTER] para voltar ao menu...")
            clear_screen()

        elif choice == "c":
            print("\n➕ CADASTRAR NOVA REDE")
            ssid = input("Nome da Rede (SSID): ").strip()
            senha = input("Senha da Rede: ").strip()
            if ssid and senha:
                MOCK_WIFI_DB.append({"ssid": ssid, "security": "WPA2-PSK", "password": senha})
                print(f"✅ Rede '{ssid}' adicionada com sucesso!")
            else:
                print("❌ Campos inválidos!")
            time.sleep(1.5)
            clear_screen()
            
        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(MOCK_WIFI_DB):
                item = MOCK_WIFI_DB[idx]
                print("\n" + "─" * 40)
                print(f"📶 Rede Selecionada : {item['ssid']}")
                print(f"🔒 Tipo de Segurança: {item['security']}")
                print(f"🔑 Senha do Wi-Fi   : {item['password']}")
                print("─" * 40)
                input("\nPressione [ENTER] para continuar...")
                clear_screen()
            else:
                print("\n❌ Número inválido! Escolha um item da lista.")
                time.sleep(1)
                clear_screen()
        else:
            print("\n❌ Opção inválida! Digite o número, 'A', 'C' ou '0'.")
            time.sleep(1)
            clear_screen()

if __name__ == "__main__":
    main()
