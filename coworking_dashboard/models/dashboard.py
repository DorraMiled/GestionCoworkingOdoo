# -*- coding: utf-8 -*-
from odoo import models, fields, api


class DashboardView(models.Model):
    _name = 'coworking.dashboard'
    _description = 'Dashboard Coworking'

    name = fields.Char(string='Dashboard', default='Dashboard Global')
    
    # Statistiques Espaces
    total_spaces = fields.Integer(string='Total Espaces', compute='_compute_stats')
    available_spaces = fields.Integer(string='Espaces Disponibles', compute='_compute_stats')
    occupied_spaces = fields.Integer(string='Espaces Occupés', compute='_compute_stats')
    maintenance_spaces = fields.Integer(string='Espaces en Maintenance', compute='_compute_stats')
    
    # Statistiques Réservations
    total_bookings = fields.Integer(string='Total Réservations', compute='_compute_stats')
    confirmed_bookings = fields.Integer(string='Réservations Confirmées', compute='_compute_stats')
    total_revenue = fields.Float(string='CA Total (TND)', compute='_compute_stats')
    
    # Statistiques Feedbacks
    total_feedbacks = fields.Integer(string='Total Avis', compute='_compute_stats')
    average_rating = fields.Float(string='Note Moyenne', compute='_compute_stats')
    
    @api.depends('name')
    def _compute_stats(self):
        for record in self:
            # Espaces
            spaces = self.env['coworking_space.space'].search([])
            record.total_spaces = len(spaces)
            record.available_spaces = len(spaces.filtered(lambda s: s.is_available))
            record.occupied_spaces = record.total_spaces - record.available_spaces
            record.maintenance_spaces = len(spaces.filtered(lambda s: s.availability_status == 'maintenance'))
            
            # Réservations
            bookings = self.env['booking_management.booking'].search([])
            record.total_bookings = len(bookings)
            record.confirmed_bookings = len(bookings.filtered(lambda b: b.state in ['confirmed', 'in_progress']))
            record.total_revenue = sum(bookings.mapped('total_price'))
            
            # Feedbacks
            feedbacks = self.env['feedback_system.feedback'].search([])
            record.total_feedbacks = len(feedbacks)
            record.average_rating = sum(feedbacks.mapped('rating_overall')) / len(feedbacks) if feedbacks else 0.0
