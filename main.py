from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.carousel import Carousel

import bibleapi
import bible_database

from requests import ConnectionError

w = 800
h = 600

class VerseCard(BoxLayout):
    verse = StringProperty("")
    reference = StringProperty("")
    src = StringProperty("")

class MainLayout(BoxLayout):
    def on_kv_post(self, base_widget):
        self.change_b1()
        self.change_b2()
        self.change_b3()

    def change_b1(self):
        b1_api = bibleapi.BibleApiClient()

        # Find the first VerseCard
        b1_card = self.ids.get("b1")
        
        # Get verse and reference
        try:
            b1_ref = b1_api.get_reference()
            b1_text = b1_api.get_text()
        except ConnectionError:
            if b1_card:
                b1_card.verse = "No WiFi/Mobile Data Connection"
                b1_card.reference = "Please restart the app to try again..."
            return
            
        if b1_card:
            global w, h
            b1_card.verse = b1_text
            b1_card.reference = b1_ref
            
            b1_card.src = f"https://picsum.photos/seed/picsum/{w}/{h}"
            
    def change_b2(self):
        b2_api = bibleapi.BibleApiClient()

        # Find the first VerseCard
        b2_card = self.ids.get("b2")
        
        # Get verse and reference
        try:
            b2_ref = b2_api.get_reference()
            b2_text = b2_api.get_text()
        except ConnectionError:
            if b2_card:
                b2_card.verse = "No WiFi/Mobile Data Connection"
                b2_card.reference = "Please restart the app to try again..."
            return

        if b2_card:
            global w, h
            b2_card.verse = b2_text
            b2_card.reference = b2_ref
            
            b2_card.src = f"https://picsum.photos/seed/564/{w}/{h}"
            
    def change_b3(self):
        b3_api = bibleapi.BibleApiClient()

        # Find the first VerseCard
        b3_card = self.ids.get("b3")
        
        # Get verse and reference
        try:
            b3_ref = b3_api.get_reference()
            b3_text = b3_api.get_text()
        except ConnectionError:
            if b3_card:
                b3_card.verse = "No WiFi/Mobile Data Connection"
                b3_card.reference = "Please restart the app to try again..."
            return
            
        if b3_card:
            global w, h
            b3_card.verse = b3_text
            b3_card.reference = b3_ref
            
            b3_card.src = f"https://picsum.photos/seed/789/{w}/{h}"

class BreadWorksApp(App):
    def build(self):
        return Builder.load_file("main.kv")

if __name__ == "__main__":
    BreadWorksApp().run()
