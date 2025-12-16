{
    'name': 'Access Control',
    'version': '1.0',
    'category': 'Security',
    'summary': 'Contrôle daccès par QR Code',
    'description': 'Génération automatique de QR Codes ou badges pour accès aux salles.',
    'author': 'dorramiled',
    'depends': ['base', 'mail', 'coworking_space'],
    'external_dependencies': {
        'python': ['qrcode'],
    },
    'data': [
        'security/ir.model.access.csv',
        'views/actions.xml',
        'views/access_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
