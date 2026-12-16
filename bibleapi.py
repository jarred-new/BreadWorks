import requests

class BibleApiClient:
    def __init__(self):
        self.translation = "kjv"
        self.verse_data = None

    def refresh_random_verse(self):
        response = requests.get(
            url=f"https://bible-api.com/data/{self.translation}/random"
        )
        response.raise_for_status()
        self.verse_data = response.json()
            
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
