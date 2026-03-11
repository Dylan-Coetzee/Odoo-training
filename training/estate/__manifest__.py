{
    "name" : "Real Estate",
    "summary" : "Real Estate is a real estate",
    "version" : "19.0.1.0.0",
    'author': 'Dylan Coetzee',
    'category': 'Real Estate',
    "license" : "OEEL-1",
    'installable': True,
    "application" : True,
    "depends" : ["crm"],
    "data": [
        #SECUIRTY
        "security/res_groups.xml",
        "security/ir.model.access.csv",
        #VIEWS
        "views/estate_property_views.xml",
        "views/estate_menu.xml",
        #MENUS
    ],
    "demo": [
        "demo/demo.xml"
    ]
}