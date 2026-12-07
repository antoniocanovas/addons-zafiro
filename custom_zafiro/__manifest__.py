{
    'name': 'Custom Zafiro',
    'version': '19.0.1.0.0',
    'category': '',
    'description': u"""
Zafiro particular customizations
""",
    'author': 'Serincloud',
    'depends': [
        'shelter_website',
        'calendar',
        'muk_web_theme',
    ],
    'data': [
        'views/sale_order_views.xml',
        'views/calendar_event_views.xml',
        'views/website_templates.xml',
    ],
    'license': 'AGPL-3',
    'installable': True,
}
