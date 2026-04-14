# Trabalho – MQTT: Last Will e Retain Flag

## O que é Last Will and Testament (LWT)?

O **LWT** é uma mensagem configurada pelo cliente MQTT no momento da conexão com o broker. Caso o cliente se desconecte de forma **inesperada** (queda de rede, crash, etc.), o broker publica automaticamente essa mensagem em um tópico pré-definido, avisando os demais assinantes sobre a desconexão.

### Quando usar?

- **Monitoramento de dispositivos IoT**: Saber quando um sensor ou atuador ficou offline.
- **Sistemas críticos**: Acionar alertas quando um dispositivo de saúde, segurança ou industrial parar de responder.
- **Presença de dispositivos**: Manter um registro de quais dispositivos estão online/offline em uma rede.

### Impactos em sistemas IoT reais

| Aspecto               | Impacto                                                     |
| --------------------- | ----------------------------------------------------------- |
| **Confiabilidade**    | Permite detecção automática de falhas sem polling constante |
| **Tempo de resposta** | O broker notifica imediatamente sobre a desconexão          |
| **Manutenção**        | Facilita a identificação de dispositivos com problemas      |
| **Segurança**         | Permite acionar protocolos de contingência automaticamente  |

---

## O que é Retain Flag?

A **Retain Flag** indica ao broker que ele deve **armazenar a última mensagem** publicada em um tópico. Quando um novo cliente assina esse tópico, ele recebe imediatamente a última mensagem retida, sem precisar esperar uma nova publicação.

### Quando usar?

- **Estado atual de sensores**: Um novo subscriber quer saber a temperatura atual assim que se conecta, sem esperar a próxima leitura.
- **Configurações de dispositivos**: Publicar configurações retidas para que dispositivos que se reconectem recebam as configurações mais recentes.
- **Status de dispositivos**: Manter o status online/offline atualizado para qualquer novo assinante.

### Impactos em sistemas IoT reais

| Aspecto             | Impacto                                                              |
| ------------------- | -------------------------------------------------------------------- |
| **Disponibilidade** | Novos clientes têm acesso imediato ao último estado conhecido        |
| **Eficiência**      | Evita que novos assinantes fiquem sem dados até a próxima publicação |
| **Consistência**    | Garante que todos os clientes tenham a mesma visão do estado atual   |
| **Armazenamento**   | O broker mantém uma mensagem por tópico retido (consumo mínimo)      |

---

## Comparação entre LWT e Retain Flag

| Característica     | LWT                                      | Retain Flag                               |
| ------------------ | ---------------------------------------- | ----------------------------------------- |
| **Quando atua**    | Na desconexão inesperada do cliente      | Em cada publicação configurada com retain |
| **Quem configura** | O cliente, ao conectar                   | O publisher, ao publicar                  |
| **Propósito**      | Notificar sobre falhas                   | Fornecer último estado conhecido          |
| **Persistência**   | Mensagem publicada apenas ao desconectar | Mensagem armazenada até ser substituída   |

---

## Como executar

### Pré-requisitos

```bash
pip install paho-mqtt
```

> É necessário ter acesso a um broker MQTT. O código usa o broker público `test.mosquitto.org`.

### Executar

1. **Primeiro**, inicie o subscriber (em um terminal):

   ```bash
   python subscriber.py
   ```

2. **Depois**, inicie o publisher (em outro terminal):

   ```bash
   python publisher.py
   ```

3. Observe no subscriber:
   - Mensagens de temperatura sendo recebidas
   - Quando o publisher é encerrado abruptamente (Ctrl+C), a mensagem LWT é recebida
   - Ao reiniciar o subscriber, a última temperatura é recebida imediatamente (retain flag)

---
