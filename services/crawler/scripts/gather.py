import json

from pika.spec import BasicProperties
from pika.channel import Channel
from ..scraper import InstagramScraper
from ..output import *
from ..pipeline import *

SCRAPER = {
    "instagram": InstagramScraper()
}

PIPELINE = {
    "default": [
        pipelinePrint,
        pipelinePrint2
    ]
}

def callback(ch: Channel, method, properties: BasicProperties, body):
    payload: dict = json.loads(body)    
    scraper = SCRAPER[payload.get("source", "instagram")]

    print("Seeding: " + str(body))

    for post in scraper.seeds_from_tag(
        tag = payload.get("tag", "banjir"),
        amount = payload.get("amount", 10)
    ):
        print(post.caption)

    ch.basic_ack(method.delivery_tag)
