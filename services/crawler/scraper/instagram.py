import json
import os
import sys

from typing import Iterable
from pathlib import Path
from urllib.parse import unquote
from instagrapi import Client
from instagrapi.extractors import extract_media_v1
from instagrapi.types import Media
from ._base import Scraper
from ..output import *

SESSION_FILE = Path("session.json")
SESSIONID_FILE = Path(".sessionid")

# Instagram's current Relay doc_id for Hashtag / Keyword Search Explore Grid
KEYWORD_SEARCH_EXPLORE_DOC_ID = "30002314729354907"

def get_client() -> Client:
    cl = Client()
    cl.delay_range = [1, 3]

    sessionid = os.environ.get("IG_SESSIONID")
    if not sessionid and SESSIONID_FILE.exists():
        sessionid = SESSIONID_FILE.read_text(encoding="utf-8").strip()

    username = os.environ.get("IG_USERNAME")
    password = os.environ.get("IG_PASSWORD")
    verification_code = os.environ.get("IG_2FA_CODE", "")

    if SESSION_FILE.exists():
        print(f"Loading existing session from {SESSION_FILE}...")
        cl.load_settings(SESSION_FILE)
        if sessionid:
            return cl

    if sessionid:
        print("Logging in via sessionid...")
        cl.login_by_sessionid(unquote(sessionid))
        cl.dump_settings(SESSION_FILE)
        return cl

    if username and password:
        print(f"Logging in as {username}...")
        cl.login(username, password, verification_code=verification_code)
        cl.dump_settings(SESSION_FILE)
        return cl

    if SESSION_FILE.exists():
        return cl

    raise RuntimeError(
        "Missing credentials. Set IG_SESSIONID, put sessionid in .sessionid, "
        "or set IG_USERNAME and IG_PASSWORD."
    )


def fetch_hashtag_medias(cl: Client, tag: str, amount: int = 5) -> list[Media]:
    clean_tag = tag.lstrip("#").strip()
    data = cl.public_doc_id_graphql_request(
        doc_id=KEYWORD_SEARCH_EXPLORE_DOC_ID,
        variables={
            "query": f"#{clean_tag}",
            "search_session_id": "",
            "serp_session_id": "",
        },
        url=cl.GRAPHQL_PUBLIC_WEB_API_URL,
        include_lsd=True,
        include_fb_dtsg=True,
    )

    edges = (data.get("xdt_fbsearch__top_serp_graphql") or {}).get("edges") or []
    raw_items = []
    for edge in edges:
        node = edge.get("node") or {}
        for item in node.get("items") or []:
            raw_items.append(item)

    extracted: list[Media] = []
    for item in raw_items:
        try:
            extracted.append(extract_media_v1(item))
        except Exception as exc:
            print(f"Warning: skipping malformed media node: {exc}")

    # Sort descending by taken_at so the most recent posts appear first
    extracted.sort(key=lambda m: m.taken_at or 0, reverse=True)
    return extracted[:amount]

class InstagramScraper(Scraper):
    client: Client

    def __init__(self):
        super().__init__()
        self.client = get_client()

    def _fetch_hashtag_medias(self, tag: str, amount: int = 5) -> list[Media]:
        clean_tag = tag.lstrip("#").strip()
        cl = self.client
        data = cl.public_doc_id_graphql_request(
            doc_id=KEYWORD_SEARCH_EXPLORE_DOC_ID,
            variables={
                "query": f"#{clean_tag}",
                "search_session_id": "",
                "serp_session_id": "",
            },
            url=cl.GRAPHQL_PUBLIC_WEB_API_URL,
            include_lsd=True,
            include_fb_dtsg=True,
        )

        edges = (data.get("xdt_fbsearch__top_serp_graphql") or {}).get("edges") or []
        raw_items = []
        for edge in edges:
            node = edge.get("node") or {}
            for item in node.get("items") or []:
                raw_items.append(item)

        extracted: list[Media] = []
        for item in raw_items:
            try:
                extracted.append(extract_media_v1(item))
            except Exception as exc:
                print(f"Warning: skipping malformed media node: {exc}")

        extracted.sort(key=lambda m: m.taken_at or 0, reverse=True)
        return extracted[:amount]        

    def seeds_from_tag(self, tag, amount = 5) -> Iterable[PostInformation]:
        medias = self._fetch_hashtag_medias(tag, amount=amount)
        for idx, m in enumerate(medias, 1):
            post_url = f"https://www.instagram.com/p/{m.code}/"
            item = {
                "rank": idx,
                "id": str(m.id),
                "pk": str(m.pk),
                "code": m.code,
                "url": post_url,
                "taken_at": m.taken_at.isoformat() if m.taken_at else None,
                "username": m.user.username if m.user else None,
                "full_name": m.user.full_name if m.user else None,
                "media_type": m.media_type,
                "like_count": m.like_count,
                "comment_count": m.comment_count,
                "caption_text": m.caption_text,
                "thumbnail_url": str(m.thumbnail_url) if m.thumbnail_url else None,
            }
            
            yield PostInformation(
                source="instagram:tags",
                url=post_url,
                taken_at=item["taken_at"],
                caption=m.caption_text,
                thumbnail_bob=item["thumbnail_url"],
                metadata=item
            ).fill_followed_tags()
