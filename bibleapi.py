from urllib.parse import quote

import requests


BOOK_IDS = frozenset(
    "GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH "
    "EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL "
    "AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT "
    "ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS "
    "1PE 2PE 1JN 2JN 3JN JUD REV".split()
)


def normalize_book_selector(selector):
    if not isinstance(selector, str):
        raise ValueError("Book selector must be a string")

    selector = selector.strip().upper()
    if not selector:
        return ""

    book_ids = [book.strip() for book in selector.split(",")]
    if any(not book for book in book_ids):
        raise ValueError("Book selector contains an empty book ID")
    if len(book_ids) == 1 and book_ids[0] in ("OT", "NT"):
        return book_ids[0]
    if any(book in ("OT", "NT") or book not in BOOK_IDS for book in book_ids):
        raise ValueError("Use OT, NT, or comma-separated Bible book IDs")

    return ",".join(dict.fromkeys(book_ids))


class BibleApiClient:
    def __init__(self):
        self.translation = "kjv"
        self.book_selector = ""
        self.verse_data = None

    def refresh_random_verse(self):
        url = f"https://bible-api.com/data/{self.translation}/random"
        if self.book_selector:
            url += "/" + quote(self.book_selector, safe=",")

        response = requests.get(
            url=url
        )
        response.raise_for_status()
        self.verse_data = response.json()

    def set_book_selector(self, selector):
        normalized_selector = normalize_book_selector(selector)
        if normalized_selector != self.book_selector:
            self.book_selector = normalized_selector
            self.verse_data = None
            
    def set_trans(self, selected_trans):
        if isinstance(selected_trans, str):
            self.translation = selected_trans
            self.verse_data = None
        else:
            raise ValueError("Not a Valid string for translation")
                    
    def get_reference(self):
        verse = self.verse_data.get("random_verse", self.verse_data)
        return f'{verse["book"]} {verse["chapter"]}:{verse["verse"]}'
        
    def get_reference_with_trans(self):
        verse = self.verse_data.get("random_verse", self.verse_data)
        translation_id = verse.get("translation_id") or self.translation
        return (
            self.get_reference()
            + " ("
            + translation_id.upper()
            + ")"
        )
            
    def get_text(self):
        verse = self.verse_data.get("random_verse", self.verse_data)
        return verse["text"]
