# -*- coding: utf-8 -*-
from odoo import models, fields
from odoo.orm.commands import Command


class SaleOrder(models.Model):
	_inherit = 'sale.order'
	
	def action_confirm(self):
		super(SaleOrder,self).action_confirm()
		if self.amount_untaxed < 1500:
			rec = self.env.ref('auto_add_delivery_charge.product_data1')
			line = [Command.create(
				{
					'product_id': rec.product_variant_id.id,
					'product_uom_qty': 1,
					'price_unit': 99,
					'order_id': self.id,
				}
			)]
			self.update({
				'order_line':line,
			})
	