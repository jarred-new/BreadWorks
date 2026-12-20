import json

from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.settings import SettingOptions
from kivy.uix.textinput import TextInput
from kivy.uix.togglebutton import ToggleButton


class SearchableSettingOptions(SettingOptions):
    def _create_popup(self, _instance):
        if _instance is not self:
            return

        content = BoxLayout(
            orientation='vertical',
            spacing=dp(8),
            padding=dp(12)
        )
        popup_size = (
            min(dp(520), Window.width * 0.92),
            min(dp(560), Window.height * 0.85)
        )
        self.popup = Popup(
            title=self.title,
            content=content,
            size_hint=(None, None),
            size=popup_size
        )

        search = TextInput(
            hint_text='Search translations',
            multiline=False,
            size_hint_y=None,
            height=dp(44)
        )
        search.bind(text=self._filter_options)
        content.add_widget(search)

        scroll = ScrollView(do_scroll_x=False)
        self._option_rows = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(4)
        )
        self._option_rows.bind(
            minimum_height=self._option_rows.setter('height')
        )
        scroll.add_widget(self._option_rows)
        content.add_widget(scroll)

        cancel = Button(
            text='Cancel',
            size_hint_y=None,
            height=dp(44)
        )
        cancel.bind(on_release=self.popup.dismiss)
        content.add_widget(cancel)

        self._search_input = search
        self._filter_options(search, '')
        self.popup.open()

    def _filter_options(self, _search, value):
        if _search is not self._search_input:
            return

        query = value.strip().casefold()
        options = [
            option for option in self.options
            if query in option.casefold()
        ]
        self._option_rows.clear_widgets()

        if not options:
            self._option_rows.add_widget(Label(
                text='No translations found',
                size_hint_y=None,
                height=dp(44)
            ))
            return

        for option in options:
            button = ToggleButton(
                text=option,
                state='down' if option == self.value else 'normal',
                group=str(self.uid),
                size_hint_y=None,
                height=dp(44)
            )
            button.bind(on_release=self._select_option)
            self._option_rows.add_widget(button)

    def _select_option(self, button):
        self.value = button.text
        self.popup.dismiss()


general_settings = json.dumps([
    {
        'type': 'title',
        'title': 'Bible'
    },
    {
        'type': 'bool',
        'title': 'Show Translation on the reference',
        'desc': 'Toggle to show or hide the translation on the reference',
        'section': 'general',
        'key': 'show_translation'
    },
    {
        'type': 'searchable_options',
        'title': 'Bible Translation',
        'desc': 'Search or scroll to choose a translation',
        'section': 'general',
        'key': 'bible_translation',
        'options': [
            'cherokee', 'cuv-simp', 'cuv', 'bkr', 'danish', 
            'statenvertaling', 'asv', 'bsb', 'bbe', 'darby',
            'dra', 'kjv', 'web', 'oeb-cw', 'webbe', 'oeb-us',
            'biblia', 'luther191', 'leningrad', 'karoli',
            'riveduta', 'bungo', 'kougo', 'clementine', 'norwegian',
            'gdanska', 'arc1911', 'tftp', 'bdl', 'blivre', 'blt', 'bpm',
            'onbv', 'rccv', 'synodal', 'bes', 'pddpt', 'rv1909', 'vbl',
            'swahili', 'swedish', 'tagalog', 'cadman'
        ]
    },
    {
        'type': 'string',
        'title': 'Selected Random Book or Testament',
        'desc': 'Select a random book or testament to display (e.g OT, NT, or MAT, MRK, etc.)',
        'section': 'general',
        'key': 'selected_random_book_testament'
    },
    {
        'type': 'title',
        'title': 'Carousel'
    },
    {
        'type': 'bool',
        'title': 'Loop Scrolling',
        'desc': 'Make scrolling of each verses in a loop',
        'section': 'general',
        'key': 'loop_scroll'
    },
    {
        'type': 'bool',
        'title': 'Index Dots',
        'desc': 'Show Dots to indicate the current page',
        'section': 'general',
        'key': 'index_dots'
    },
    {
        'type': 'options',
        'title': 'Scrolling Direction',
        'section': 'general',
        'key': 'scroll_direction',
        'options': ['right', 'left', 'top', 'bottom']
    }
])

appearance_settings = json.dumps([
    {
        'type': 'title',
        'title': 'Text Size'
    },
    {
        'type': 'numeric',
        'title': 'Text Size',
        'desc': 'Adjust the size of the text',
        'section': 'appearance',
        'key': 'text_size'
    },
    {
        'type': 'numeric',
        'title': 'Reference Size',
        'desc': 'Adjust the size of the reference',
        'section': 'appearance',
        'key': 'reference_size'
    },
    {
        'type': 'title',
        'title': 'Background Image'
    },
    {
        'type': 'bool',
        'title': 'Use Background Image',
        'desc': 'Toggle to use a background image (Powered by Lorem Picsum)',
        'section': 'appearance',
        'key': 'use_background_image'
    },
    {
        'type': 'bool',
        'title': 'Greyscale Background Image',
        'desc': 'Toggle to convert the background image to greyscale',
        'section': 'appearance',
        'key': 'greyscale_background_image'
    },
    {
        'type': 'bool',
        'title': 'Blur Background Image',
        'desc': 'Toggle to apply a blur effect to the background image',
        'section': 'appearance',
        'key': 'blur_background_image'
    }
])