from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.carousel import Carousel

import bibleapi
import bible_database

class VerseCard(BoxLayout):
    verse = StringProperty("")
    reference = StringProperty("")

class MainLayout(BoxLayout):
    def on_kv_post(self, base_widget):
        self.change_b1()
        self.change_b2()
        self.change_b3()

    def change_b1(self):
        b1_api = bibleapi.BibleApiClient()

        # Get verse and reference
        b1_ref = b1_api.get_reference()
        b1_text = b1_api.get_text()

        # Find the first VerseCard
        b1_card = self.ids.get("b1")

        if b1_card:
            b1_card.verse = b1_text
            b1_card.reference = b1_ref
            
    def change_b2(self):
        b2_api = bibleapi.BibleApiClient()

        # Get verse and reference
        b2_ref = b2_api.get_reference()
        b2_text = b2_api.get_text()

        # Find the first VerseCard
        b2_card = self.ids.get("b2")

        if b2_card:
            b2_card.verse = b2_text
            b2_card.reference = b2_ref
            
    def change_b3(self):
        b3_api = bibleapi.BibleApiClient()

        # Get verse and reference
        b3_ref = b3_api.get_reference()
        b3_text = b3_api.get_text()

        # Find the first VerseCard
        b3_card = self.ids.get("b3")

        if b3_card:
            b3_card.verse = b3_text
            b3_card.reference = b3_ref

class BreadWorksApp(App):
    def build(self):
        return Builder.load_file("main.kv")

    def on_button_press(self):
        print("Kivy button tapped!")

if __name__ == "__main__":
    BreadWorksApp().run()
