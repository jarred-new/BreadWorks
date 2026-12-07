import requests

class BibleApiClient:
    def __init__(self):
        self.book = "John" # default book
        self.chapter = 3
        self.verse = 16
        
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
            
    def get_reference(self):
        bible_ref_grabber = requests.get(
            url=f"https://bible-api.com/{self.book}%20{self.chapter}:{self.verse}"
        )
        
        bible_ref_json = bible_ref_grabber.json()
        
        return bible_ref_json["reference"]
            
    def get_text(self):
        bible_text_grabber = requests.get(
            url=f"https://bible-api.com/{self.book}%20{self.chapter}:{self.verse}"
        )
        
        bible_text_json = bible_text_grabber.json()
        
        return bible_text_json["text"]
            