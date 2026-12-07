{
    'name': 'CRM Website',
    'version': '19.0.1.0.0',
    'category': '',
    'description': u"""
Website and eCommerce devs
""",
    'author': 'Serincloud',
    'depends': [
        'shelter_pet',
        'website_sale',
        'website_sale_stock',
    ],
    'data': [
        'views/product_views.xml',
        'views/website_templates.xml',
    ],
    'license': 'AGPL-3',
    'installable': True,
}
