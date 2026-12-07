from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout

import bibleapi

class VerseCard(BoxLayout):
    verse = StringProperty("")
    reference = StringProperty("")

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.change_b1()
    
    def change_b1(self):
        b1_api = bibleapi.BibleApiClient()
        # verse and reference
        b1_ref = b1_api.get_reference()
        b1_text = b1_api.get_text()
        
        self.ids.b1.verse = b1_text
        self.ids.b1.reference = b1_text

class BreadWorksApp(App):
    def build(self):
        return Builder.load_file("main.kv")

    def on_button_press(self):
        print("Kivy button tapped!")


if __name__ == "__main__":
    BreadWorksApp().run()