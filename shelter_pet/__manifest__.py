{
    'name': 'Shelter Pets',
    'version': '19.0.1.0.0',
    'category': 'Product',
    'description': u"""
Base module for Pets as Odoo Products.
""",
    'author': 'Serincloud',
    'depends': [
        'contacts',
        'product',
        'project',
        'stock',
        'account',
        'project_type',
        'base_automation',
    ],
    "data": [
        "data/product_stage.xml",
        "security/ir.model.access.csv",
        "views/res_partner_views.xml",
        "views/product_views.xml",
        "views/project_task_views.xml",
        "views/stock_location_views.xml",
        "views/res_company_views.xml",
        "views/res_users_views.xml",
        "data/partner_type.xml",
        "views/menu_views.xml",
    ],
    'license': 'AGPL-3',
    'installable':True,
    'application':False,
}
