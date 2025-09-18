{
    'name':'To-Do App',
    'author':"Sohaila Fetiany",
    'version':"17.0.0.1.0",
    'license':'LGPL-3',
    'depends':["base","mail","contacts"],
    'data':[
        'security/ir.model.access.csv',
        'views/todo_menus.xml',
        'views/todo_task_view.xml',

    ],

      'application':True,
      'installable': True,
}