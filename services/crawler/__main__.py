import pika
from .scripts.gather import callback

EXCHANGE = "crawler"

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)
channel = connection.channel()
workers = [
    {
        "name": "gather",
        "callback": callback,
        "auto_act": False
    }, {
        "name": "fulfill",
        "callback": print,
        "auto_act": False
    }
]

channel.exchange_declare(
    exchange=EXCHANGE,
    exchange_type="direct",
    durable=True
)

for worker in workers:
    queue_name = EXCHANGE + "." + worker["name"]
    channel.queue_declare(
        queue= queue_name,
        durable=True
    )

    channel.queue_bind(
        queue=queue_name,
        routing_key=worker["name"],
        exchange=EXCHANGE
    )    

    channel.basic_consume(
        queue=queue_name,
        on_message_callback=worker["callback"],
        auto_ack=worker.get("auto_act", True)
    )

channel.start_consuming()
