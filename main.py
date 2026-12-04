from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout


class VerseCard(BoxLayout):
    verse = StringProperty("")
    reference = StringProperty("")

class MainLayout(BoxLayout):
    pass


class SmartIdeKivyApp(App):
    def build(self):
        return Builder.load_file("main.kv")

    def on_button_press(self):
        print("Kivy button tapped!")


if __name__ == "__main__":
    SmartIdeKivyApp().run()