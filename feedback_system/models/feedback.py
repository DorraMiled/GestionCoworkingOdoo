from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class Feedback(models.Model):
    _name = 'feedback_system.feedback'
    _description = 'Feedback'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    partner_id = fields.Many2one('res.partner', string='Client', required=True, tracking=True)
    space_id = fields.Many2one('coworking_space.space', string='Espace', required=True, tracking=True)
    
    # Notations
    rating_overall = fields.Integer(string='Note globale', required=True, tracking=True)
    rating_comfort = fields.Integer(string='Confort', tracking=True)
    rating_cleanliness = fields.Integer(string='Propreté', tracking=True)
    rating_equipment = fields.Integer(string='Équipements', tracking=True)
    rating_noise = fields.Integer(string='Calme', tracking=True)
    rating_connectivity = fields.Integer(string='Connectivité', tracking=True)
    
    # Commentaires
    comment = fields.Text(string='Commentaire', tracking=True)
    positive_points = fields.Text(string='Points positifs')
    negative_points = fields.Text(string='Points négatifs')
    suggestions = fields.Text(string='Suggestions d\'amélioration')
    
    # Informations
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('published', 'Publié'),
        ('archived', 'Archivé')
    ], string='Statut', default='draft', tracking=True)
    
    is_public = fields.Boolean(string='Public', default=True, tracking=True)
    response = fields.Text(string='Réponse de l\'équipe')
    response_date = fields.Datetime(string='Date de réponse', readonly=True)
    
    # Computed
    rating_average = fields.Float(string='Moyenne', compute='_compute_rating_average')
    
    @api.depends('rating_comfort', 'rating_cleanliness', 'rating_equipment', 'rating_noise', 'rating_connectivity')
    def _compute_rating_average(self):
        for feedback in self:
            ratings = [
                feedback.rating_comfort,
                feedback.rating_cleanliness,
                feedback.rating_equipment,
                feedback.rating_noise,
                feedback.rating_connectivity
            ]
            valid_ratings = [r for r in ratings if r > 0]
            feedback.rating_average = sum(valid_ratings) / len(valid_ratings) if valid_ratings else 0.0
    
    @api.constrains('rating_overall', 'rating_comfort', 'rating_cleanliness', 'rating_equipment', 'rating_noise', 'rating_connectivity')
    def _check_ratings(self):
        for feedback in self:
            ratings = [
                feedback.rating_overall,
                feedback.rating_comfort,
                feedback.rating_cleanliness,
                feedback.rating_equipment,
                feedback.rating_noise,
                feedback.rating_connectivity
            ]
            for rating in ratings:
                if rating and (rating < 1 or rating > 5):
                    raise ValidationError(_('Les notes doivent être entre 1 et 5.'))
    
    def action_publish(self):
        """Publier le feedback"""
        self.write({'state': 'published'})
    
    def action_archive(self):
        """Archiver le feedback"""
        self.write({'state': 'archived'})
    
    def write(self, vals):
        """Ajouter la date de réponse automatiquement"""
        if 'response' in vals and vals.get('response'):
            vals['response_date'] = fields.Datetime.now()
        return super(Feedback, self).write(vals)
    