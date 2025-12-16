# -*- coding: utf-8 -*-
{
    'name': 'Coworking Dashboard',
    'version': '1.1',
    'category': 'Productivity',
    'summary': 'Dashboard global pour le coworking',
    'description': 'Dashboard avec analyses des espaces, réservations et feedbacks.',
    'author': 'dorramiled',
    'depends': ['base', 'coworking_space', 'booking_management', 'feedback_system'],
    'data': [
        'security/ir.model.access.csv',
        'data/dashboard_data.xml',
        'views/dashboard_main.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'coworking_dashboard/static/src/css/dashboard.css',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
   
}
