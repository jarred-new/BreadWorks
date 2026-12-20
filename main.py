import random
import threading
import os
import sys
import tempfile
from datetime import datetime, timedelta

from kivy.app import App
from kivy.clock import Clock
from kivy.clock import mainthread
from kivy.lang import Builder
from kivy.logger import Logger
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.settings import SettingsWithSpinner
from kivy.metrics import sp
from kivy.utils import platform

from plyer import filechooser

import bibleapi
#import bible_database
import app_settings

from requests import ConnectionError, HTTPError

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

    def set_random_book_testament(self, selector):
        normalized_selector = bibleapi.normalize_book_selector(selector)
        self.b1_api.set_book_selector(normalized_selector)
        self.b2_api.set_book_selector(normalized_selector)
        self.b3_api.set_book_selector(normalized_selector)
        return normalized_selector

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
        except HTTPError as exc:
            Logger.error(
                "Verse: selected book/testament is unavailable for this "
                "translation: %s",
                exc
            )
            if b1_card:
                b1_card.verse = "No verse available for this selection"
                b1_card.reference = "Try another book or Bible translation."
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
        except HTTPError as exc:
            Logger.error(
                "Verse: selected book/testament is unavailable for this "
                "translation: %s",
                exc
            )
            if b2_card:
                b2_card.verse = "No verse available for this selection"
                b2_card.reference = "Try another book or Bible translation."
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
        except HTTPError as exc:
            Logger.error(
                "Verse: selected book/testament is unavailable for this "
                "translation: %s",
                exc
            )
            if b3_card:
                b3_card.verse = "No verse available for this selection"
                b3_card.reference = "Try another book or Bible translation."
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
        if not selection:
            return

        if isinstance(selection, (list, tuple)):
            if not selection:
                return
            filename = selection[0]
        else:
            filename = selection

        filename = os.fspath(filename)
        if not filename:
            return

        root_name, extension = os.path.splitext(filename)
        if extension.lower() != ".png":
            filename = root_name + ".png"

        main_carousel = self.ids.get("main_carousel")
        if not main_carousel or not getattr(main_carousel, "current_slide", None):
            Logger.error("Export: no verse slide is available")
            return

        try:
            parent = os.path.dirname(os.path.abspath(filename))
            if parent:
                os.makedirs(parent, exist_ok=True)
            main_carousel.current_slide.export_to_png(filename)
            if not os.path.isfile(filename) or os.path.getsize(filename) == 0:
                raise IOError("PNG export did not create an image file")
            Logger.info("Export: saved image to %s", filename)
        except Exception as exc:
            Logger.exception("Export: could not save image: %s", exc)

class BreadWorksApp(App):
    def build(self):
        self.settings_cls = SettingsWithSpinner
        self.use_kivy_settings = True
        if platform == "android":
            kv_path = "main.kv"
        else:
            app_directory = os.path.dirname(os.path.abspath(sys.argv[0]))
            kv_path = os.path.join(app_directory, "main.kv")
        root = Builder.load_file(kv_path)
        
        root.change_trans(
            str(self.config.get('general', 'bible_translation'))
        )

        selector_setting = 'selected_random_book_testament'
        try:
            normalized_selector = root.set_random_book_testament(
                self.config.get('general', selector_setting)
            )
        except ValueError as exc:
            Logger.error(
                "Settings: invalid random book/testament selector (%s); "
                "using all books",
                exc
            )
            normalized_selector = root.set_random_book_testament("")
        if self.config.get('general', selector_setting) != normalized_selector:
            self.config.set('general', selector_setting, normalized_selector)
        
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
            'selected_random_book_testament': '',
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
        # Debugging: Uncomment the following line to log setting changes
        # print(f"Setting changed -> Section: {section}, Key: {key}, New Value: {value}")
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
        elif key == 'selected_random_book_testament':
            try:
                normalized_selector = self.root.set_random_book_testament(
                    str(value)
                )
            except ValueError as exc:
                Logger.error(
                    "Settings: invalid random book/testament selector: %s",
                    exc
                )
                config.set(
                    section,
                    key,
                    self.root.b1_api.book_selector
                )
                return

            if normalized_selector != value:
                config.set(section, key, normalized_selector)
            trans_show = bool(
                config.getboolean('general', 'show_translation')
            )
            self.root.change_b1(trans_show)
            self.root.change_b2(trans_show)
            self.root.change_b3(trans_show)
        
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
            self._export_android()
            return

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        pictures_directory = os.path.normpath(os.path.join(
            os.path.expanduser("~"),
            "Pictures"
        ))
        if not os.path.isdir(pictures_directory):
            pictures_directory = os.path.expanduser("~")

        default_path = os.path.normpath(os.path.join(
            pictures_directory,
            f"breadworks-{timestamp}.png"
        ))

        try:
            filechooser.save_file(
                title="Export verse image",
                path=default_path,
                on_selection=self.root.export_img
            )
        except Exception as exc:
            Logger.exception("Export: could not open save dialog: %s", exc)

    def _export_android(self):
        try:
            from android import activity, mActivity
            from jnius import autoclass, cast
            Intent = autoclass("android.content.Intent")
            String = autoclass("java.lang.String")
            Activity = autoclass("android.app.Activity")
        except Exception as exc:
            Logger.exception("Export: Android export is unavailable: %s", exc)
            return

        if getattr(self, "_android_export_temp_file", None):
            Logger.warning("Export: an Android export is already in progress")
            return

        main_carousel = self.root.ids.get("main_carousel")
        current_slide = getattr(main_carousel, "current_slide", None)
        if not current_slide:
            Logger.error("Export: no verse slide is available")
            return

        temp_file = None
        try:
            temp_file = tempfile.NamedTemporaryFile(
                suffix=".png",
                delete=False
            )
            temp_file.close()
            current_slide.export_to_png(temp_file.name)
            if not os.path.isfile(temp_file.name) or os.path.getsize(temp_file.name) == 0:
                raise IOError("PNG export did not create an image file")
        except Exception as exc:
            if temp_file and os.path.exists(temp_file.name):
                try:
                    os.unlink(temp_file.name)
                except OSError as cleanup_exc:
                    Logger.error(
                        "Export: could not remove temporary image: %s",
                        cleanup_exc
                    )
            Logger.exception("Export: could not capture Android image: %s", exc)
            return

        self._android_export_temp_file = temp_file.name

        activity_bound = False
        try:
            self._android_export_request_code = random.randint(700000, 799999)
            timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            intent = Intent(Intent.ACTION_CREATE_DOCUMENT)
            intent.addCategory(Intent.CATEGORY_OPENABLE)
            intent.setType("image/png")
            intent.putExtra(
                Intent.EXTRA_TITLE,
                f"breadworks-{timestamp}.png"
            )

            chooser = Intent.createChooser(
                intent,
                cast("java.lang.CharSequence", String("Export verse image"))
            )

            self._android_export_activity = activity
            self._android_export_intent_class = Intent
            self._android_export_activity_class = Activity
            self._android_export_callback = self._on_android_export_result
            activity.bind(on_activity_result=self._android_export_callback)
            activity_bound = True
            mActivity.startActivityForResult(
                chooser,
                self._android_export_request_code
            )
        except Exception as exc:
            if activity_bound:
                activity.unbind(on_activity_result=self._android_export_callback)
            self._cleanup_android_export_file()
            Logger.exception("Export: could not open Android save dialog: %s", exc)

    def _cleanup_android_export_file(self):
        temp_path = getattr(self, "_android_export_temp_file", None)
        self._android_export_temp_file = None
        if temp_path and os.path.exists(temp_path):
            try:
                os.unlink(temp_path)
            except OSError as exc:
                Logger.error("Export: could not remove temporary image: %s", exc)

    def _on_android_export_result(self, request_code, result_code, data):
        request_code_expected = getattr(
            self, "_android_export_request_code", None
        )
        if request_code != request_code_expected:
            return

        activity = getattr(self, "_android_export_activity", None)
        callback = getattr(self, "_android_export_callback", None)
        if activity and callback:
            activity.unbind(on_activity_result=callback)

        Activity = getattr(self, "_android_export_activity_class", None)
        if not Activity or result_code != Activity.RESULT_OK or not data:
            self._cleanup_android_export_file()
            return

        temp_path = getattr(self, "_android_export_temp_file", None)
        try:
            from android import mActivity

            uri = data.getData()
            if not uri:
                Logger.error("Export: Android did not return a destination")
                return

            if not temp_path or not os.path.isfile(temp_path):
                raise IOError("The captured Android image is unavailable")

            resolver = mActivity.getContentResolver()
            output_stream = resolver.openOutputStream(uri)
            if output_stream is None:
                raise IOError("Could not open Android output destination")

            try:
                with open(temp_path, "rb") as image_file:
                    while True:
                        chunk = image_file.read(64 * 1024)
                        if not chunk:
                            break
                        output_stream.write(bytearray(chunk))

                output_stream.flush()
            finally:
                output_stream.close()

            Logger.info("Export: saved Android image")
        except Exception as exc:
            Logger.exception("Export: could not save Android image: %s", exc)
        finally:
            self._cleanup_android_export_file()

if __name__ == "__main__":
    if "--smoke-test" not in sys.argv[1:]:
        BreadWorksApp().run()
