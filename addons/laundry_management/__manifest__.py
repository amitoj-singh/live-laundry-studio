{
    'name': 'Laundry Management',
    'version': '1.0',
    'license': 'LGPL-3',
    'category': 'Services',
    'summary': 'Manage laundry orders, items and workflow',
    'author': 'Amitoj Singh',
    'depends': ['base', 'contacts', 'sale_management', 'account'],
    'data': [
        'security/ir.model.access.csv',
        # 'views/laundry_item_views.xml',
        'views/laundry_menus.xml',
        'views/laundry_order_views.xml',
    ],
    'installable': True,
    'application': True,
}