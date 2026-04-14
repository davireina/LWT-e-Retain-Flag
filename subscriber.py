import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883

TOPICO_TEMPERATURA = "iot/navarro/sensor/temperatura"
TOPICO_STATUS = "iot/navarro/sensor/status"

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("Subscriber conectado!")
        print("Inscrevendo nos tópicos...\n")

        client.subscribe(TOPICO_TEMPERATURA, qos=1)
        client.subscribe(TOPICO_STATUS, qos=1)

        print("\nAguardando mensagens...\n")
        print("=" * 60)
    else:
        print(f"Falha na conexão. Código: {rc}")

def on_message(client, userdata, msg):
    topico = msg.topic
    payload = msg.payload.decode("utf-8")
    retain = msg.retain

    tag_retain = " [RETAIN - mensagem armazenada]" if retain else ""

    if topico == TOPICO_STATUS:
        if "OFFLINE" in payload:
            # Esta mensagem veio do LWT
            print(f"LWT RECEBIDO: {payload}{tag_retain}")
        else:
            print(f"STATUS: {payload}{tag_retain}")
            if retain:
                print("   Mensagem retida: este era o último status conhecido")

    elif topico == TOPICO_TEMPERATURA:
        print(f"  TEMPERATURA: {payload}{tag_retain}")
        if retain:
            print("   Mensagem retida: esta era a última leitura antes de você conectar")

    print("-" * 60)

def on_disconnect(client, userdata, rc, properties=None, reason_code=None):
    print(f"\n Desconectado do broker (código: {rc})")

def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect

    print("Conectando ao broker MQTT...")
    client.connect(BROKER, PORT, keepalive=60)

    print("\nDemonstração MQTT - Last Will e Retain Flag")
    print("=" * 60)
    print("Este subscriber irá mostrar:")
    print("  • Mensagens de temperatura (com Retain Flag)")
    print("  • Status do sensor (com LWT)")
    print("  • Pressione Ctrl+C para sair")
    print("=" * 60 + "\n")

    try:
        client.loop_forever()
    except KeyboardInterrupt:
        print("\n\n Subscriber encerrado.")
        client.disconnect()

if __name__ == "__main__":
    main()
