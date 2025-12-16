{
    'name': 'Booking Management',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Gestion des réservations en ligne',
    'description': 'Réservation de bureaux et salles avec paiement intégré.',
    'author': 'dorramiled',
    'depends': ['base', 'mail', 'sale_management', 'account', 'coworking_space', 'calendar', 'product'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'data/product_data.xml',
        'views/actions.xml',
        'views/booking_views.xml',
    ],
    'installable': True,#pour indiquer que le module peut être installé
    'application': True,#indique que le module est une application principale
    'license': 'LGPL-3',#license pour les modules open source
}
