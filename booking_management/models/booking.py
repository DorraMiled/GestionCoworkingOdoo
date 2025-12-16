from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta

class Booking(models.Model):
    _name = 'booking_management.booking'
    _description = 'Réservation'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'start_datetime desc'

    name = fields.Char(string='Référence', required=True, copy=False, readonly=True, default=lambda self: _('New'))
    partner_id = fields.Many2one('res.partner', string='Client', required=True, tracking=True)
    user_id = fields.Many2one('res.users', string='Responsable', default=lambda self: self.env.user, tracking=True)
    space_id = fields.Many2one('coworking_space.space', string='Espace réservé', required=True, tracking=True)
    
    # Dates et durée
    start_datetime = fields.Datetime(string='Date/Heure de début', required=True, tracking=True)
    end_datetime = fields.Datetime(string='Date/Heure de fin', required=True, tracking=True)
    duration_hours = fields.Float(string='Durée (heures)', compute='_compute_duration')
    duration_days = fields.Float(string='Durée (jours)', compute='_compute_duration')
    
    # Type de réservation
    booking_type = fields.Selection([
        ('hourly', 'Horaire'),
        ('daily', 'Journalier'),
        ('monthly', 'Mensuel')
    ], string='Type de réservation', required=True, default='hourly', tracking=True)
    
    # Produit/Service
    product_id = fields.Many2one('product.product', string='Produit/Service', 
                                  domain="[('type', '=', 'service')]",
                                  tracking=True, help="Sélectionnez un abonnement, pack d'heures ou service additionnel")
    
    # Tarification
    unit_price = fields.Float(string='Prix unitaire', compute='_compute_unit_price', store=True)
    total_price = fields.Float(string='Prix total', compute='_compute_total_price', tracking=True, store=True)
    
    # Statut
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('confirmed', 'Confirmé'),
        ('in_progress', 'En cours'),
        ('done', 'Terminé'),
        ('cancel', 'Annulé')
    ], string='Statut', default='draft', tracking=True, required=True)
    
    # Intégration Sale et Account
    sale_order_id = fields.Many2one('sale.order', string='Commande', readonly=True, copy=False)
    invoice_id = fields.Many2one('account.move', string='Facture', readonly=True, copy=False)
    payment_status = fields.Selection([
        ('not_paid', 'Non payé'),
        ('partial', 'Partiellement payé'),
        ('paid', 'Payé')
    ], string='Statut paiement', compute='_compute_payment_status', store=True, tracking=True)
    
    # Relations
    access_control_id = fields.Many2one('access_control.access', string='Contrôle d\'accès', ondelete='set null')
    opportunity_id = fields.Many2one('crm.lead', string='Opportunité CRM', ondelete='set null') #non c test
    calendar_event_id = fields.Many2one('calendar.event', string='Événement calendrier', readonly=True, copy=False)
    
    # Informations supplémentaires
    notes = fields.Text(string='Notes')
    attendees_count = fields.Integer(string='Nombre de participants', default=1)
    special_requests = fields.Text(string='Demandes spéciales')
    
    # Computed
    is_overdue = fields.Boolean(string='En retard', compute='_compute_is_overdue')
    
    _sql_constraints = [
        ('check_dates', 'CHECK(end_datetime > start_datetime)', 
         'La date de fin doit être après la date de début!')
    ]
    
    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('booking_management.booking') or _('New')
        return super(Booking, self).create(vals)
    
    @api.depends('start_datetime', 'end_datetime')
    def _compute_duration(self):
        for booking in self:
            if booking.start_datetime and booking.end_datetime:
                duration = booking.end_datetime - booking.start_datetime
                booking.duration_hours = duration.total_seconds() / 3600
                booking.duration_days = duration.total_seconds() / 86400
            else:
                booking.duration_hours = 0
                booking.duration_days = 0
    
    @api.depends('space_id', 'booking_type', 'product_id')
    def _compute_unit_price(self):
        for booking in self:
            # Priorité au produit sélectionné
            if booking.product_id:
                booking.unit_price = booking.product_id.list_price
            elif booking.space_id:
                if booking.booking_type == 'hourly':
                    booking.unit_price = booking.space_id.hourly_rate
                elif booking.booking_type == 'daily':
                    booking.unit_price = booking.space_id.daily_rate
                elif booking.booking_type == 'monthly':
                    booking.unit_price = booking.space_id.monthly_rate
            else:
                booking.unit_price = 0.0
    
    @api.depends('unit_price', 'duration_hours', 'duration_days', 'booking_type', 'product_id')
    def _compute_total_price(self):
        for booking in self:
            # Si un produit est sélectionné (abonnement/pack), le prix est fixe
            if booking.product_id:
                booking.total_price = booking.unit_price
            elif booking.booking_type == 'hourly':
                booking.total_price = booking.unit_price * booking.duration_hours
            elif booking.booking_type == 'daily':
                booking.total_price = booking.unit_price * booking.duration_days
            elif booking.booking_type == 'monthly':
                booking.total_price = booking.unit_price
            else:
                booking.total_price = 0.0
    
    @api.depends('end_datetime', 'state')
    def _compute_is_overdue(self):
        now = fields.Datetime.now()
        for booking in self:
            booking.is_overdue = booking.state in ['confirmed', 'in_progress'] and booking.end_datetime < now
    
    @api.depends('sale_order_id', 'sale_order_id.invoice_ids', 'sale_order_id.invoice_ids.payment_state', 'invoice_id', 'invoice_id.payment_state')
    def _compute_payment_status(self):
        """Calcule le statut de paiement en fonction de la commande et des factures"""
        for booking in self:
            # Vérifier d'abord la facture directement liée
            if booking.invoice_id and booking.invoice_id.state != 'cancel':
                if booking.invoice_id.payment_state == 'paid':
                    booking.payment_status = 'paid'
                elif booking.invoice_id.payment_state in ['partial', 'in_payment']:
                    booking.payment_status = 'partial'
                else:
                    booking.payment_status = 'not_paid'
            # Sinon vérifier via la commande de vente
            elif booking.sale_order_id:
                # Récupérer les factures de la commande
                invoices = booking.sale_order_id.invoice_ids.filtered(
                    lambda inv: inv.move_type == 'out_invoice' and inv.state != 'cancel'
                )
                
                if not invoices:
                    booking.payment_status = 'not_paid'
                else:
                    # Vérifier le statut de paiement des factures
                    payment_states = invoices.mapped('payment_state')
                    
                    if all(state == 'paid' for state in payment_states):
                        booking.payment_status = 'paid'
                    elif any(state in ['paid', 'in_payment', 'partial'] for state in payment_states):
                        booking.payment_status = 'partial'
                    else:
                        booking.payment_status = 'not_paid'
            else:
                booking.payment_status = 'not_paid'
    
    @api.constrains('start_datetime', 'end_datetime', 'space_id')
    def _check_availability(self):
        for booking in self:
            if booking.space_id and booking.start_datetime and booking.end_datetime:
                # Vérifier les chevauchements
                overlapping = self.search([
                    ('id', '!=', booking.id),
                    ('space_id', '=', booking.space_id.id),
                    ('state', 'in', ['confirmed', 'in_progress']),
                    '|',
                    '&', ('start_datetime', '<=', booking.start_datetime), ('end_datetime', '>', booking.start_datetime),
                    '&', ('start_datetime', '<', booking.end_datetime), ('end_datetime', '>=', booking.end_datetime)
                ])
                if overlapping:
                    raise ValidationError(_('Cet espace est déjà réservé pour cette période.'))
    
    @api.constrains('attendees_count', 'space_id')
    def _check_capacity(self):
        for booking in self:
            if booking.attendees_count > booking.space_id.capacity:
                raise ValidationError(_(
                    'Le nombre de participants (%s) dépasse la capacité de l\'espace (%s).'
                ) % (booking.attendees_count, booking.space_id.capacity))
    
    def action_confirm(self):
        for booking in self:
            if not booking.space_id.is_available:
                raise UserError(_('Cet espace n\'est pas disponible.'))
            booking.write({'state': 'confirmed'})
            booking._create_sale_order()
            booking._generate_access_control()
            # Activer l'accès automatiquement
            if booking.access_control_id:
                booking.access_control_id.action_activate()
            if 'calendar.event' in self.env:
                booking._create_calendar_event()
    
    def action_start(self):
        self.write({'state': 'in_progress'})
        # S'assurer que l'accès est créé et activé
        for booking in self:
            if not booking.access_control_id:
                booking._generate_access_control()
            if booking.access_control_id:
                booking.access_control_id.action_activate()
    
    def action_complete(self):
        self.write({'state': 'done'})
    
    def action_cancel(self):
        self.write({'state': 'cancel'})
    
    def action_reset_to_draft(self):
        self.write({'state': 'draft'})
    
    def _create_sale_order(self):
        """Créer une commande de vente pour la réservation"""
        for booking in self:
            if not booking.sale_order_id:
                # Utiliser le produit sélectionné ou le produit par défaut
                product = booking.product_id
                if not product:
                    product = self.env.ref('booking_management.product_booking_service', raise_if_not_found=False)
                
                # Déterminer la quantité selon le type
                if booking.product_id:
                    # Pour les abonnements/packs, quantité = 1
                    quantity = 1
                    description = f'Réservation {booking.space_id.name} - {booking.name}\nProduit: {booking.product_id.name}'
                else:
                    # Pour les réservations horaires/journalières
                    quantity = booking.duration_hours if booking.booking_type == 'hourly' else booking.duration_days
                    description = f'Réservation {booking.space_id.name} - {booking.name}'
                
                sale_order = self.env['sale.order'].create({
                    'partner_id': booking.partner_id.id,
                    'user_id': booking.user_id.id,
                    'order_line': [(0, 0, {
                        'product_id': product.id if product else False,
                        'name': description,
                        'product_uom_qty': quantity,
                        'price_unit': booking.unit_price,
                    })]
                })
                booking.sale_order_id = sale_order.id
    
    def _generate_access_control(self):
        """Générer un contrôle d'accès pour la réservation"""
        for booking in self:
            if not booking.access_control_id and 'access_control.access' in self.env:
                access = self.env['access_control.access'].create({
                    'name': f'Accès - {booking.name}',
                    'space_id': booking.space_id.id,
                    'partner_id': booking.partner_id.id,
                    'valid_from': booking.start_datetime,
                    'valid_until': booking.end_datetime,
                })
                access.generate_qr_code()
                booking.access_control_id = access.id
    
    def action_create_access(self):
        """Créer manuellement un contrôle d'accès"""
        self.ensure_one()
        if self.access_control_id:
            raise UserError(_('Un accès existe déjà pour cette réservation.'))
        if self.state not in ['confirmed', 'in_progress']:
            raise UserError(_('La réservation doit être confirmée ou en cours pour créer un accès.'))
        self._generate_access_control()
        if self.access_control_id:
            self.access_control_id.action_activate()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'message': 'Accès créé et activé avec succès!',
                'type': 'success',
                'sticky': False,
            }
        }
    
    def action_view_access(self):
        """Voir le contrôle d'accès"""
        self.ensure_one()
        if not self.access_control_id:
            raise UserError(_('Aucun accès n\'a été créé pour cette réservation.'))
        return {
            'name': 'Contrôle d\'Accès',
            'type': 'ir.actions.act_window',
            'res_model': 'access_control.access',
            'view_mode': 'form',
            'res_id': self.access_control_id.id,
        }
    
    def action_update_payment_status(self):
        """Bouton pour forcer la mise à jour du statut de paiement"""
        for booking in self:
            booking._compute_payment_status()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'message': 'Statut de paiement mis à jour !',
                'type': 'success',
                'sticky': False,
            }
        }
    
    def _create_calendar_event(self):
        """Évenément calendrier pour la réservation"""
        if 'calendar.event' not in self.env:
            return
        for booking in self:
            if not booking.calendar_event_id:
                event = self.env['calendar.event'].create({
                    'name': f'{booking.name} - {booking.space_id.name}',
                    'start': booking.start_datetime,
                    'stop': booking.end_datetime,
                    'location': booking.space_id.name,
                    'description': f'Réservation par {booking.partner_id.name}\nEspace: {booking.space_id.name}\nType: {dict(booking._fields["booking_type"].selection).get(booking.booking_type)}',
                    'user_id': booking.user_id.id,
                    'partner_ids': [(6, 0, [booking.partner_id.id])],
                })
                booking.calendar_event_id = event.id
    
    def action_view_sale_order(self):
        self.ensure_one()
        return {
            'name': 'Commande',
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'view_mode': 'form',
            'res_id': self.sale_order_id.id,
        }
    
    def action_create_feedback(self):
        self.ensure_one()
        return {
            'name': 'Ajouter un avis',
            'type': 'ir.actions.act_window',
            'res_model': 'feedback_system.feedback',
            'view_mode': 'form',
            'context': {
                'default_space_id': self.space_id.id,
                'default_partner_id': self.partner_id.id,
            },
            'target': 'new',
        }
