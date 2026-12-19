import random
import threading

from datetime import datetime, timedelta
from kivy.app import App
from kivy.clock import Clock
from kivy.clock import mainthread
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.settings import SettingsWithSpinner
from kivy.metrics import sp
from kivy.utils import platform

from plyer import filechooser

import bibleapi
#import bible_database
import app_settings

from requests import ConnectionError

w = 800
h = 600

class VerseCard(BoxLayout):
    verse = StringProperty("")
    reference = StringProperty("")
    src = StringProperty("")

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.b1_api = bibleapi.BibleApiClient()
        self.b2_api = bibleapi.BibleApiClient()
        self.b3_api = bibleapi.BibleApiClient()
    
    def change_trans(self, trans):
        self.b1_api.set_trans(trans)
        self.b2_api.set_trans(trans)
        self.b3_api.set_trans(trans)

    def change_b1(self, trans_show):
        # Find the first VerseCard
        b1_card = self.ids.get("b1")
        
        # Get verse and reference
        try:
            if self.b1_api.verse_data is None:
                self.b1_api.refresh_random_verse()
            b1_ref = None
            if not trans_show:
                b1_ref = self.b1_api.get_reference()
            else:
                b1_ref = self.b1_api.get_reference_with_trans()    
            b1_text = self.b1_api.get_text()
        except ConnectionError:
            if b1_card:
                b1_card.verse = "No WiFi/Mobile Data Connection"
                b1_card.reference = "Please restart the app to try again..."
            return
            
        if b1_card:
            global w, h
            b1_card.verse = b1_text
            b1_card.reference = b1_ref
            
            img_random = random.randrange(start=1, stop=999)
            b1_card.src = f"https://picsum.photos/seed/{img_random}/{w}/{h}"
            
    def change_b2(self, trans_show):
        # Find the first VerseCard
        b2_card = self.ids.get("b2")
        
        # Get verse and reference
        try:
            if self.b2_api.verse_data is None:
                self.b2_api.refresh_random_verse()
            b2_ref = None
            if not trans_show:
                b2_ref = self.b2_api.get_reference()
            else:
                b2_ref = self.b2_api.get_reference_with_trans()
            b2_text = self.b2_api.get_text()
        except ConnectionError:
            if b2_card:
                b2_card.verse = "No WiFi/Mobile Data Connection"
                b2_card.reference = "Please restart the app to try again..."
            return

        if b2_card:
            global w, h
            b2_card.verse = b2_text
            b2_card.reference = b2_ref
            
            img_random = random.randrange(start=1, stop=999)
            b2_card.src = f"https://picsum.photos/seed/{img_random}/{w}/{h}"
            
    def change_b3(self, trans_show):
        # Find the first VerseCard
        b3_card = self.ids.get("b3")
        
        # Get verse and reference
        try:
            if self.b3_api.verse_data is None:
                self.b3_api.refresh_random_verse()
            b3_ref = None
            if not trans_show:
                b3_ref = self.b3_api.get_reference()
            else:
                b3_ref = self.b3_api.get_reference_with_trans()
            b3_text = self.b3_api.get_text()
        except ConnectionError:
            if b3_card:
                b3_card.verse = "No WiFi/Mobile Data Connection"
                b3_card.reference = "Please restart the app to try again..."
            return
            
        if b3_card:
            global w, h
            b3_card.verse = b3_text
            b3_card.reference = b3_ref
            
            img_random = random.randrange(start=1, stop=999)
            b3_card.src = f"https://picsum.photos/seed/{img_random}/{w}/{h}"
            
    def set_reference_size(self, size):
        b1_card = self.ids.get("b1")
        b2_card = self.ids.get("b2")
        b3_card = self.ids.get("b3")
        size = max(8, min(72, float(size)))
        
        if b1_card:
            b1_reference_label = b1_card.ids.get("reference_label")
            if b1_reference_label:
                b1_reference_label.font_size = sp(size)
        if b2_card:
            b2_reference_label = b2_card.ids.get("reference_label")
            if b2_reference_label:
                b2_reference_label.font_size = sp(size)
        if b3_card:
            b3_reference_label = b3_card.ids.get("reference_label")
            if b3_reference_label:
                b3_reference_label.font_size = sp(size)
                
    def set_verse_size(self, size):
        b1_card = self.ids.get("b1")
        b2_card = self.ids.get("b2")
        b3_card = self.ids.get("b3")
        size = max(8, min(72, float(size)))
        
        if b1_card:
            b1_verse_label = b1_card.ids.get("verse_label")
            if b1_verse_label:
                b1_verse_label.font_size = sp(size)
        if b2_card:
            b2_verse_label = b2_card.ids.get("verse_label")
            if b2_verse_label:
                b2_verse_label.font_size = sp(size)
        if b3_card:
            b3_verse_label = b3_card.ids.get("verse_label")
            if b3_verse_label:
                b3_verse_label.font_size = sp(size)
    
    def set_bg_visibility(self, visible):
        b1_card = self.ids.get("b1")
        b2_card = self.ids.get("b2")
        b3_card = self.ids.get("b3")
        
        if b1_card:
            b1_bg_image = b1_card.ids.get("bg")
            if b1_bg_image:
                b1_bg_image.opacity = 1.0 if visible else 0.0
        if b2_card:
            b2_bg_image = b2_card.ids.get("bg")
            if b2_bg_image:
                b2_bg_image.opacity = 1.0 if visible else 0.0
        if b3_card:
            b3_bg_image = b3_card.ids.get("bg")
            if b3_bg_image:
                b3_bg_image.opacity = 1.0 if visible else 0.0

    def set_loop_scroll(self, enabled):
        carousel = self.ids.get("main_carousel")
        if carousel:
            carousel.loop = bool(enabled)

    def set_scroll_direction(self, direction):
        carousel = self.ids.get("main_carousel")
        if carousel and direction in ("right", "left", "top", "bottom"):
            carousel.direction = direction

    def set_index_dots(self, visible):
        dots = self.ids.get("index_dots")
        if dots:
            dots.opacity = 1.0 if visible else 0.0
        carousel = self.ids.get("main_carousel")
        if carousel and hasattr(carousel, "bind"):
            carousel.bind(index=self._update_index_dots)
            self._update_index_dots(carousel, carousel.index)

    def _update_index_dots(self, carousel, index):
        dots = self.ids.get("index_dots")
        if not dots:
            return
        for dot_index, child in enumerate(reversed(dots.children)):
            child.opacity = 1.0 if dot_index == index else 0.45

    def set_background_effects(self, greyscale=False, blur=False):
        r = (
            ("b1", random.randrange(start=1, stop=999)), 
            ("b2", random.randrange(start=1, stop=999)), 
            ("b3", random.randrange(start=1, stop=999))
        )
        for card_id, seed in r:
            card = self.ids.get(card_id)
            if not card:
                continue
            params = []
            if greyscale:
                params.append("grayscale")
            if blur:
                params.append("blur=5")
            suffix = "?" + "&".join(params) if params else ""
            card.src = f"https://picsum.photos/seed/{seed}/{w}/{h}{suffix}"

    def schedule_daily_refresh(self):
        now = datetime.now()
        next_midnight = (now + timedelta(days=1)).replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        Clock.schedule_once(
            self._refresh_daily_verses,
            (next_midnight - now).total_seconds()
        )

    def _refresh_daily_verses(self, _dt):
        trans_show = bool(
            App.get_running_app().config.getboolean(
                'general', 'show_translation'
            )
        )
        self.b1_api.verse_data = None
        self.b2_api.verse_data = None
        self.b3_api.verse_data = None
        self.change_b1(trans_show)
        self.change_b2(trans_show)
        self.change_b3(trans_show)
        self.schedule_daily_refresh()
        
    def export_img(self, selection):
        if selection:
            main_carousel = self.ids.get("main_carousel")
            main_carousel.current_slide.export_to_png(selection)

class BreadWorksApp(App):
    def build(self):
        self.settings_cls = SettingsWithSpinner
        self.use_kivy_settings = True
        root = Builder.load_file("main.kv")
        
        root.change_trans(
            str(self.config.get('general', 'bible_translation'))
        )
        
        root.change_b1(
            bool(self.config.getboolean('general', 'show_translation'))
        )
        root.change_b2(
            bool(self.config.getboolean('general', 'show_translation'))
        )
        root.change_b3(
            bool(self.config.getboolean('general', 'show_translation'))
        )
        
        root.set_verse_size(
            float(self.config.get('appearance', 'text_size'))
        )
        root.set_reference_size(
            float(self.config.get('appearance', 'reference_size'))
        )
        root.set_bg_visibility(
            bool(self.config.getboolean('appearance', 'use_background_image'))
        )
        root.set_loop_scroll(
            bool(self.config.getboolean('general', 'loop_scroll'))
        )
        root.set_index_dots(
            bool(self.config.getboolean('general', 'index_dots'))
        )
        root.set_scroll_direction(
            str(self.config.get('general', 'scroll_direction'))
        )
        root.set_background_effects(
            greyscale=bool(self.config.getboolean(
                'appearance', 'greyscale_background_image'
            )),
            blur=bool(self.config.getboolean(
                'appearance', 'blur_background_image'
            ))
        )
        root.schedule_daily_refresh()
        return root
    
    def build_config(self, config):
        config.setdefaults('general', {
            'show_translation': 1,
            'bible_translation': 'kjv',
            'loop_scroll': 1,
            'index_dots': 0,
            'scroll_direction': 'right'
        })
        
        config.setdefaults('appearance', {
            'text_size': 32,
            'reference_size': 18,
            'use_background_image': 1,
            'greyscale_background_image': 0,
            'blur_background_image': 0
        })

    def build_settings(self, settings):
        settings.register_type(
            'searchable_options',
            app_settings.SearchableSettingOptions
        )
        settings.add_json_panel('General', self.config, data=app_settings.general_settings)
        settings.add_json_panel('Appearance', self.config, data=app_settings.appearance_settings)

    def on_config_change(self, config, section, key, value):
        print(f"Setting changed -> Section: {section}, Key: {key}, New Value: {value}")
        if not getattr(self, "root", None):
            return
        
        # General
        if key == 'show_translation':
            self.root.change_b1(
            	bool(self.config.getboolean('general', 'show_translation'))
            )
            self.root.change_b2(
                bool(self.config.getboolean('general', 'show_translation'))
            )
            self.root.change_b3(
                bool(self.config.getboolean('general', 'show_translation'))
            )
        elif key == 'bible_translation':
            self.root.change_trans(
                str(value)
            )
            
            self.root.change_b1(
            	bool(self.config.getboolean('general', 'show_translation'))
            )
            self.root.change_b2(
                bool(self.config.getboolean('general', 'show_translation'))
            )
            self.root.change_b3(
                bool(self.config.getboolean('general', 'show_translation'))
            )
        
        # Appearance
        if key == 'text_size':
            self.root.set_verse_size(float(value))
        elif key == 'reference_size':
            self.root.set_reference_size(float(value))
        elif key == 'use_background_image':
            self.root.set_bg_visibility(bool(config.getboolean(section, key)))
        elif key == 'greyscale_background_image':
            self.root.set_background_effects(
                greyscale=bool(config.getboolean(section, key)),
                blur=bool(config.getboolean(
                    'appearance', 'blur_background_image'
                ))
            )
        elif key == 'blur_background_image':
            self.root.set_background_effects(
                greyscale=bool(config.getboolean(
                    'appearance', 'greyscale_background_image'
                )),
                blur=bool(config.getboolean(section, key))
            )
        elif key == 'loop_scroll':
            self.root.set_loop_scroll(bool(config.getboolean(section, key)))
        elif key == 'index_dots':
            self.root.set_index_dots(bool(config.getboolean(section, key)))
        elif key == 'scroll_direction':
            self.root.set_scroll_direction(str(value))
            
    def export(self):
        if platform == "android":
            from android.permissions import request_permissions, Permission
            request_permissions([
    		    Permission.READ_EXTERNAL_STORAGE,
    		    Permission.WRITE_EXTERNAL_STORAGE
    		])
            
        filechooser.save_file(
            on_selection=self.root.export_img
        )

if __name__ == "__main__":
    BreadWorksApp().run()
