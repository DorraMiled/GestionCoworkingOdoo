from odoo import models, fields

class ProjectTask(models.Model):
    _inherit = 'project.task'
    
    coworking_space_id = fields.Many2one('coworking_space.space', string='Espace coworking')
#pour les taches des projet comme nettoyage et maintenance des espaces coworking =< mais on l'a enlevé 