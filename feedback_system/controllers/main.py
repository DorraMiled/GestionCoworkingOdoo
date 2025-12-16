from odoo import http
from odoo.http import request


class FeedbackController(http.Controller):

    @http.route('/feedback/submit', type='http', auth='public', website=True, csrf=False)
    def feedback_form(self, **kw):
        """Page du formulaire de feedback public"""
        spaces = request.env['coworking_space.space'].sudo().search([])
        return request.render('feedback_system.feedback_form_template', {
            'spaces': spaces,
        })

    @http.route('/feedback/submit/confirm', type='http', auth='public', website=True, methods=['POST'], csrf=False)
    def feedback_submit(self, **post):
        """Soumission du formulaire de feedback"""
        try:
            # Vérifier le partenaire
            partner_name = post.get('partner_name')
            partner_email = post.get('partner_email')
            
            # Chercher le partenaire par email
            partner = request.env['res.partner'].sudo().search([
                ('email', '=', partner_email)
            ], limit=1)
            
            # Si le partenaire n'existe pas, afficher une erreur
            if not partner:
                return request.render('feedback_system.feedback_error_template', {
                    'error_message': "Vous n'êtes pas client de CoWorky. Veuillez vous inscrire d'abord ou vérifier votre adresse email ou de passer une réservation par telephone!!",
                })
            
            # Créer le feedback
            feedback_vals = {
                'partner_id': partner.id,
                'space_id': int(post.get('space_id')),
                'rating_overall': int(post.get('rating_overall')) if post.get('rating_overall') else 0,
                'rating_comfort': int(post.get('rating_comfort', 0)) if post.get('rating_comfort') else False,
                'rating_cleanliness': int(post.get('rating_cleanliness', 0)) if post.get('rating_cleanliness') else False,
                'rating_equipment': int(post.get('rating_equipment', 0)) if post.get('rating_equipment') else False,
                'rating_noise': int(post.get('rating_noise', 0)) if post.get('rating_noise') else False,
                'rating_connectivity': int(post.get('rating_connectivity', 0)) if post.get('rating_connectivity') else False,
                'comment': post.get('comment', ''),
                'positive_points': post.get('positive_points', ''),
                'negative_points': post.get('negative_points', ''),
                'suggestions': post.get('suggestions', ''),
                'state': 'draft',
                'is_public': True,
            }
            
            feedback = request.env['feedback_system.feedback'].sudo().create(feedback_vals)
            
            return request.render('feedback_system.feedback_thanks_template', {
                'feedback': feedback,
                'partner_name': partner.name,
            })
            
        except Exception as e:
            return request.render('feedback_system.feedback_error_template', {
                'error_message': str(e),
            })

    @http.route('/feedback/list', type='http', auth='public', website=True)
    def feedback_list(self, **kw):
        """Liste publique des feedbacks publiés"""
        feedbacks = request.env['feedback_system.feedback'].sudo().search([
            ('state', '=', 'published'),
            ('is_public', '=', True)
        ], order='create_date desc')
        
        return request.render('feedback_system.feedback_list_template', {
            'feedbacks': feedbacks,
        })
