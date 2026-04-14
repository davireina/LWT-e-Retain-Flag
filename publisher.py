import paho.mqtt.client as mqtt
import time
import random

BROKER = "test.mosquitto.org"
PORT = 1883

TOPICO_TEMPERATURA = "iot/navarro/sensor/temperatura"
TOPICO_STATUS = "iot/navarro/sensor/status"

LWT_TOPIC = TOPICO_STATUS
LWT_MESSAGE = "OFFLINE - Sensor desconectado inesperadamente!"
LWT_QOS = 1
LWT_RETAIN = True

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("Publisher conectado!")
        client.publish(TOPICO_STATUS, "ONLINE - Sensor ativo", qos=1, retain=True)
    else:
        print(f"Falha na conexão. Código: {rc}")

def on_disconnect(client, userdata, rc, properties=None, reason_code=None):
    print(f"Desconectado do broker (código: {rc})")

def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    client.will_set(
        topic=LWT_TOPIC,
        payload=LWT_MESSAGE,
        qos=LWT_QOS,
        retain=LWT_RETAIN
    )

    client.on_connect = on_connect
    client.on_disconnect = on_disconnect

    print("Conectando ao broker...")
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    time.sleep(2)

    print("\nPublicando leituras de temperatura...")
    print("   (Pressione Ctrl+C para simular queda do sensor)\n")

    try:
        while True:
            # Simula leitura de temperatura
            temperatura = round(random.uniform(20.0, 35.0), 1)
            mensagem = f"{temperatura}°C"

            client.publish(
                TOPICO_TEMPERATURA,
                mensagem,
                qos=1,
                retain=True
            )
            print(f"  Temperatura publicada (com RETAIN): {mensagem}")

            time.sleep(3)

    except KeyboardInterrupt:
        print("\n\n Simulando desconexão abrupta do sensor...")
        try:
            client._sock.close()
        except Exception:
            pass
        print("   Sensor desligado. Verifique o subscriber para a mensagem LWT.")

if __name__ == "__main__":
    main()
