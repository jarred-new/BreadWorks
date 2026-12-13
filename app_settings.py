import json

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
        'type': 'options',
        'title': 'Bible Translation',
        'desc': 'Select the Bible translation to display',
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