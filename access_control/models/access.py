from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import qrcode
from io import BytesIO
import base64
import uuid
import json

class AccessControl(models.Model):
    _name = 'access_control.access'
    _description = 'Contrôle d\'accès'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(string='Nom', required=True, tracking=True)
    access_code = fields.Char(string='Code d\'accès', readonly=True, copy=False)
    badge_number = fields.Char(string='Numéro de badge', copy=False)
    
    # Relations
    partner_id = fields.Many2one('res.partner', string='Personne', required=True, tracking=True)
    space_id = fields.Many2one('coworking_space.space', string='Espace', required=True, tracking=True)
    
    # Validité
    valid_from = fields.Datetime(string='Valide à partir de', required=True, tracking=True)
    valid_until = fields.Datetime(string='Valide jusqu\'à', required=True, tracking=True)
    is_active = fields.Boolean(string='Actif', default=True, tracking=True)
    
    # QR Code et Badge
    qr_code = fields.Binary(string='QR Code', readonly=True, attachment=True)
    qr_code_data = fields.Text(string='Données QR Code', readonly=True)
    
    # Type d'accès
    access_type = fields.Selection([
        ('qr', 'QR Code'),
        ('badge', 'Badge physique'),
        ('both', 'QR Code et Badge')
    ], string='Type d\'accès', default='qr', required=True, tracking=True)
    
    # Logs d'accès
    access_count = fields.Integer(string='Nombre d\'accès', default=0)
    last_access_date = fields.Datetime(string='Dernier accès')
    
    # Statut
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('active', 'Actif'),
        ('expired', 'Expiré'),
        ('revoked', 'Révoqué')
    ], string='Statut', default='draft', compute='_compute_state', store=True, tracking=True)
    
    notes = fields.Text(string='Notes')
    
    @api.model
    def create(self, vals):
        if not vals.get('access_code'):
            vals['access_code'] = str(uuid.uuid4())[:8].upper()
        return super(AccessControl, self).create(vals)
    
    @api.depends('valid_from', 'valid_until', 'is_active')
    def _compute_state(self):
        now = fields.Datetime.now()
        for access in self:
            if not access.is_active:
                access.state = 'revoked'
            elif access.valid_until < now:
                access.state = 'expired'
            elif access.valid_from <= now <= access.valid_until:
                access.state = 'active'
            else:
                access.state = 'draft'
    
    @api.constrains('valid_from', 'valid_until')
    def _check_validity_dates(self):
        for access in self:
            if access.valid_until <= access.valid_from:
                raise ValidationError(_('La date de fin doit être après la date de début.'))
    
    def generate_qr_code(self):
        """Générer le QR Code pour l'accès"""
        for rec in self:
            qr_data = {
                'access_code': rec.access_code,
                'space_id': rec.space_id.id,
                'space_name': rec.space_id.name,
                'partner_name': rec.partner_id.name,
                'valid_from': rec.valid_from.isoformat() if rec.valid_from else '',
                'valid_until': rec.valid_until.isoformat() if rec.valid_until else '',
            }
            rec.qr_code_data = json.dumps(qr_data)
            
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(rec.qr_code_data)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color="black", back_color="white")
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            rec.qr_code = base64.b64encode(buffer.getvalue())
    
    def action_activate(self):
        """Activer l'accès"""
        for rec in self:
            if not rec.qr_code:
                rec.generate_qr_code()
            rec.write({'is_active': True})
            # Forcer le recalcul du statut
            rec._compute_state()
    
    def action_revoke(self):
        """Révoquer l'accès"""
        self.write({'is_active': False})
    
    def action_regenerate_qr(self):
        """Regénérer le QR Code"""
        self.write({'access_code': str(uuid.uuid4())[:8].upper()})
        self.generate_qr_code()
