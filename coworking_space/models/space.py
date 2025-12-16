from odoo import models, fields, api
from odoo.exceptions import ValidationError

class CoworkingSpace(models.Model):
    _name = 'coworking_space.space'
    _description = 'Espace Coworking'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nom', required=True, tracking=True)
    code = fields.Char(string='Code', required=True, copy=False, tracking=True)
    space_type = fields.Selection([
        ('office', 'Bureau Privé'),
        ('meeting', 'Salle de Réunion'),
        ('open', 'Open Space'),
        ('phone_booth', 'Cabine Téléphonique')
    ], string='Type', required=True, tracking=True)
    
    capacity = fields.Integer(string='Capacité', required=True, default=1, tracking=True)
    surface_area = fields.Float(string='Surface (m²)', tracking=True)
    floor = fields.Char(string='Étage')
    
    # Disponibilité
    is_available = fields.Boolean(string='Disponible', default=True, tracking=True)
    availability_status = fields.Selection([
        ('available', 'Disponible'),
        ('occupied', 'Occupé'),
        ('maintenance', 'Maintenance'),
        ('reserved', 'Réservé')
    ], string='Statut', default='available', tracking=True)
    
    # Équipements
    equipment_ids = fields.Many2many('coworking_space.equipment', string='Équipements')
    has_wifi = fields.Boolean(string='WiFi', default=True)
    has_projector = fields.Boolean(string='Projecteur')
    has_whiteboard = fields.Boolean(string='Tableau Blanc')
    has_tv = fields.Boolean(string='Écran TV')
    has_air_conditioning = fields.Boolean(string='Climatisation')
    
    # Tarification
    currency_id = fields.Many2one('res.currency', string='Devise', default=lambda self: self.env.company.currency_id)
    hourly_rate = fields.Monetary(string='Tarif Horaire', currency_field='currency_id', tracking=True)
    daily_rate = fields.Monetary(string='Tarif Journalier', currency_field='currency_id', tracking=True)
    monthly_rate = fields.Monetary(string='Tarif Mensuel', currency_field='currency_id', tracking=True)
    
    # Relations
    booking_count = fields.Integer(string='Nombre de réservations', compute='_compute_booking_count')
    project_id = fields.Many2one('project.project', string='Projet de maintenance')  #pour les projets 
    #Un espace → lié à UN projet /Plusieurs espaces peuvent avoir le MÊME projet
    task_ids = fields.One2many('project.task', 'coworking_space_id', string='Tâches de maintenance')
    task_count = fields.Integer(string='Nombre de tâches', compute='_compute_task_count')
    
    # Images
    image_1920 = fields.Image(string='Image', max_width=1920, max_height=1920)
    image_128 = fields.Image(string='Image 128', related='image_1920', max_width=128, max_height=128, store=True)
    
    # Description
    description = fields.Html(string='Description')
    notes = fields.Text(string='Notes internes')
    
    # Statistiques
    average_rating = fields.Float(string='Note Moyenne', compute='_compute_average_rating')
    feedback_count = fields.Integer(string='Nombre d\'avis', compute='_compute_feedback_count')
    
    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Le code de l\'espace doit être unique!')
    ]
    
    def action_set_available(self):
        """Marquer l'espace comme disponible"""
        for space in self:
            space.write({
                'availability_status': 'available',
                'is_available': True
            })
    
    def action_set_occupied(self):
        """Marquer l'espace comme occupé"""
        for space in self:
            space.write({
                'availability_status': 'occupied',
                'is_available': False
            })
    
    def action_set_maintenance(self):
        """Marquer l'espace en maintenance"""
        for space in self:
            space.write({
                'availability_status': 'maintenance',
                'is_available': False
            })
    
    def action_set_reserved(self):
        """Marquer l'espace comme réservé"""
        for space in self:
            space.write({
                'availability_status': 'reserved',
                'is_available': False
            })
    
    def _compute_booking_count(self):
        for space in self:
            if 'booking_management.booking' in self.env:
                space.booking_count = self.env['booking_management.booking'].search_count([('space_id', '=', space.id)])
            else:
                space.booking_count = 0
    
    def _compute_average_rating(self):
        for space in self:
            if 'feedback_system.feedback' in self.env:
                #Récupère les enregistrements de feedback liés à cet espace
                feedbacks = self.env['feedback_system.feedback'].search([('space_id', '=', space.id)])
                if feedbacks:
                    ratings = [f.rating_overall for f in feedbacks if f.rating_overall]
                    space.average_rating = sum(ratings) / len(ratings) if ratings else 0.0
                else:
                    space.average_rating = 0.0
            else:
                space.average_rating = 0.0
    
    def _compute_feedback_count(self):
        for space in self:
            if 'feedback_system.feedback' in self.env:
                space.feedback_count = self.env['feedback_system.feedback'].search_count([('space_id', '=', space.id)])
            else:
                space.feedback_count = 0
                
    #taches on a pas besoin (test)
    def _compute_task_count(self):
        for space in self:
            if 'project.task' in self.env:
                space.task_count = self.env['project.task'].search_count([('coworking_space_id', '=', space.id)])
            else:
                space.task_count = 0
    
    @api.constrains('capacity')
    def _check_capacity(self):
        for space in self:
            if space.capacity < 1:
                raise ValidationError("La capacité doit être au moins de 1 personne.")
    
    #voir les rservations
    def action_view_bookings(self):
        # S'assure qu'on travaille sur 1 seul enregistrement
        self.ensure_one()
        return {
            'name': 'Réservations',
            'type': 'ir.actions.act_window',
            'res_model': 'booking_management.booking',
            'view_mode': 'list,form,calendar',
            'domain': [('space_id', '=', self.id)],
            'context': {'default_space_id': self.id}
        }
    
    def action_view_tasks(self):
        self.ensure_one()
        return {
            'name': 'Tâches de maintenance',
            'type': 'ir.actions.act_window',
            'res_model': 'project.task',
            'view_mode': 'list,form,kanban',
            'domain': [('coworking_space_id', '=', self.id)],
            'context': {'default_coworking_space_id': self.id, 'default_project_id': self.project_id.id if self.project_id else False}
        }


class CoworkingEquipment(models.Model):
    _name = 'coworking_space.equipment'
    _description = 'Équipement Coworking'
    
    name = fields.Char(string='Nom', required=True)
    code = fields.Char(string='Code')
    equipment_type = fields.Selection([
        ('furniture', 'Mobilier'),
        ('electronic', 'Électronique'),
        ('network', 'Réseau'),
        ('comfort', 'Confort'),
        ('other', 'Autre')
    ], string='Type', required=True)
    description = fields.Text(string='Description')
    is_available = fields.Boolean(string='Disponible', default=True)
