from odoo import fields, models


class DgSpecialOffer(models.Model):
    """A promotional offer shown on the public website.

    Same card-plus-detail shape as dg.news: the list endpoint returns the
    title, teaser and image for a grid, and the detail endpoint adds the long
    body. Ordered by `sequence` rather than by date, because offers are a
    curated list someone arranges deliberately, not a reverse-chronological
    feed.
    """
    _name = 'dg.special.offer'
    _description = 'Website Special Offer'
    _order = 'sequence, id'

    name = fields.Char(string='Title', required=True, translate=True)
    short_description = fields.Text(
        string='Short Description', required=True, translate=True,
        help='Plain-text teaser shown on the offer card. Formatting is not published.',
    )
    full_description = fields.Html(
        string='Full Description', translate=True, sanitize=True,
        help='Offer body, authored in the rich-text editor and published as HTML.',
    )
    image = fields.Image(string='Image', attachment=True)
    sequence = fields.Integer(default=10)
    is_published = fields.Boolean(string='Published', default=False, index=True, copy=False)
