# -*- coding: utf-8 -*-
{
    'name': "Auto Add Delivery Charge",
    'version' : '20.0.1.0.0',
    'depends' : ['base','sale'],
    'summary' : 'Automatically adds delivery charge',
    'author' : 'Taarzan',
    'category' : 'Sales',
    'website': 'https://www.cybrosys.com/',
    'license': 'LGPL-3',
    'sequence': 2,
    'installable' : True,
    'description' : "Automatically adds a delivery charge when SO is less than a set amount",
    'data' : [
        'security/ir.access.csv',
        'data/product_data.xml',
    ],
}