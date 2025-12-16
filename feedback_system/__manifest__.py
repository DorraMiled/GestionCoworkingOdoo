{
    'name': 'Feedback System',
    'version': '1.0',
    'category': 'Productivity',
    'summary': 'Système de notation des espaces',
    'description': 'Notation du confort, propreté, etc., avec statistiques.',
    'author': 'dorramiled',
    'depends': ['base', 'mail', 'coworking_space', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/actions.xml',
        'views/feedback_views.xml',
        'views/website_templates.xml',
        'views/website_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
