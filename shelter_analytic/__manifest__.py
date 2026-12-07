{
    'name': 'Shelter Analytic',
    'version': '19.0.1.0.0',
    'category': '',
    'description': u"""
Shelter pet analytic
""",
    'author': 'Serincloud',
    'depends': [
        'shelter_pet',
        'product_analytic',
    ],
    'data': [
        'data/analytic_plan.xml',
        'views/product_views.xml',
        'views/res_company_views.xml',
    ],
    'license': 'AGPL-3',
    'installable': True,
}
