import json

general_settings = json.dumps([
    {
        'type': 'title',
        'title': 'Settings'
    },
    {
        'type': 'bool',
        'title': 'Show Translation on the reference',
        'desc': 'Toggle to show or hide the translation on the reference',
        'section': 'general',
        'key': 'show_translation'
    },
    {
        'type': 'string',
        'title': 'Bible Translation',
        'desc': 'Select the Bible translation to display',
        'section': 'general',
        'key': 'bible_translation'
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