from odoo import fields, models


class RealEstate(models.Model):
    _name = 'real.estate'
    _description = 'Real Estate Model'

    active = fields.Boolean(default=True)
    state = fields.Selection(
        [
            ('new', 'New'),
            ('received', 'Offer Received'),
            ('accepted', 'Offer Accepted'),
            ('sold', 'Sold'),
            ('cancelled', 'Cancelled'),
        ],
        required=True,
        copy=False,
        default='new',
    )
    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()

    #default date set
    def _default_date(self):
        return fields.Date.today()

    date = fields.Date()
    date_availability = fields.Date(default=_default_date)
    expected_price = fields.Float(required=True)
    selling_price = fields.Float()
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
