import paho.mqtt.client as mqtt
import json

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload)
        print(f"[Bridge {data['bridge_id']}] Stress: {data['stress']} MPa | Temp: {data['temperature']} °C")
        # TODO: Push to PostgreSQL database
    except json.JSONDecodeError:
        print("Invalid sensor payload received")

client = mqtt.Client()
client.on_message = on_message
client.connect("mqtt.danube-upgrade.local", 1883)
client.subscribe("danube/bridge/#")
client.loop_forever()
