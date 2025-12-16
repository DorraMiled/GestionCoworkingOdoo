{
    'name': 'Coworking Space',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'Gestion des espaces coworking',
    'description': 'Gestion des bureaux, salles de réunion et open spaces.',
    'author': 'dorramiled',
    'depends': ['base', 'mail', 'crm', 'project', 'sale', 'product', 'uom'],
    'data': [
        'security/ir.model.access.csv',
        'data/product_data.xml',
        'views/actions.xml',
        'views/coworking_space_views.xml',
    ],
    'installable': True, #pour indiquer que le module peut être installé
    'application': True, #indique que le module est une application principale
    'license': 'LGPL-3',  #license pour les modules open source
}
