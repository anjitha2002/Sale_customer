{
    'name' : 'Sale Customer Reference',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'author':'You',
    'license':'LGPL-3',
    'summary': 'add  Customer Reference',
    'depends':  ['sale','sale_stock','account','stock'],

    'data': [
        'security/ir.model.access.csv',
        'report/sale_order_report.xml',
             'views/wizard_view.xml',
             'views/sale_order_view.xml',
             'views/stock_picking_view.xml',
             'views/account_move_view.xml',
        'data/sequence.xml',

             ],

    'installable':True,
    'application': True,
}