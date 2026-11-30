from typing import Iterable

from .scraper import InstagramScraper
from .output import *
from .pipeline import *


SCRAPER = {
    "instagram": InstagramScraper()
}

PIPELINE = {
    "default": [
        pipelinePrint,
        pipelinePrint2
    ]
}

def seed_from_tags(
        source: str,
        tagName: str,
        pipeline = PIPELINE["default"]
    ) -> list[PostInformation]:

    scraper = SCRAPER.get(source)
    data = scraper.seeds_from_tag(tagName, 10)

    def fetch_comments(media_id: str) :
        cl = scraper.client
        pk = cl.media_pk_from_code(media_id)
        md = cl.media_id(pk)

        return cl.media_comments(md, 10)

    breakpoint()

    # for pipe in pipeline:
    #     data = pipe(scraper, data)
        
    # return list(data)

if __name__ == "__main__":
    from ..bob import BlockObject

    seed_from_tags("instagram", "#jakarta")
    # bob = BlockObject()
    
    # for da in data:
    #     print(da.caption)
