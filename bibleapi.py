import requests

class BibleApiClient:
    def __init__(self):
        # defaults
        self.book = "John"
        self.chapter = 3
        self.verse = 16
        self.translation = "kjv"
        
        self.bible_ref_grabber = requests.get(
            url=f"https://bible-api.com/{self.book}+{self.chapter}:{self.verse}?translation={self.translation}"
        )
        
        self.bible_text_grabber = requests.get(
            url=f"https://bible-api.com/{self.book}+{self.chapter}:{self.verse}?translation={self.translation}"
        )
        
    def set_book(self, selected_book):
        if not selected_book == str:
        	self.book = str(selected_book).lower()
        else:
            self.book = selected_book.lower()
            
    def set_chapter(self, selected_chapter):
        if isinstance(selected_chapter, int):
            self.chapter = int(selected_chapter)
        else:
            raise ValueError("Not a Valid integer for chapter")    
            
    def set_verse(self, selected_verse):
        if isinstance(selected_verse, str):
            self.verse = selected_verse
        else:
            raise ValueError("Not a Valid string for verse")
            
    def set_trans(self, selected_trans):
        if isinstance(selected_trans, str):
            self.translation = selected_trans
            url = f"https://bible-api.com/{self.book}+{self.chapter}:{self.verse}?translation={self.translation}"
            self.bible_ref_grabber = requests.get(url=url)
            self.bible_text_grabber = requests.get(url=url)
        else:
            raise ValueError("Not a Valid string for translation")
                    
            
    def get_reference(self):
        bible_ref_json = self.bible_ref_grabber.json()
        
        return bible_ref_json["reference"]
        
    def get_reference_with_trans(self):
        bible_ref_json = self.bible_ref_grabber.json()
        
        return bible_ref_json["reference"] + " (" + bible_ref_json["translation_id"].upper() + ")"
            
    def get_text(self):
        bible_text_json = self.bible_text_grabber.json()
        
        return bible_text_json["text"]
            