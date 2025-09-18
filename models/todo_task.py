from odoo import models,fields,api

class ToDoTask(models.Model):
    _name="todo.task"
    _inherit=['mail.thread','mail.activity.mixin']
    _description ='ToDO Task'



    name=fields.Char(string="Task Name")

    assign_to_id=fields.Many2one(
        'res.partner',
        string="Assign To",
        tracking=True
    )
    description=fields.Char()
    due_date=fields.Date(string="Due Date",tracking=True)
    state=fields.Selection([
        ('new','New'),
        ('in_progress','In Progress'),
        ('completed','Completed'),
        ('close','Close'),
    ],tracking=True)


    line_ids=fields.One2many('todo.task.line','todo_task_id')
    active=fields.Boolean(default=True)
    is_late=fields.Boolean(default=False)


    def check_due_date(self):
        print("inside check_due_date method")
        todo_ids = self.search([])
        for task in todo_ids:
            print(task)
            if task.due_date and task.due_date > fields.Date.today():
                is_late=True



    @api.onchange('state')
    def action_new(self):
        for record in self:
            if record.state!='new':
                record.state='new'

    def action_in_progress(self):
        for record in self:
            if record.state!='in_progress':
                record.state='in_progress'

    def action_completed(self):
        for record in self:
            if record.state!='completed':
                record.state='completed'

    def action_close(self):
        for record in self:
            if record.state!='close':
                record.state='close'




class ToDo_Task_line(models.Model):
    _name="todo.task.line"
    _description = "ToDo Task Line"

    timesheet=fields.Date(string="Timesheet",tracking=True)
    timesheet_name=fields.Char(string="Timesheet Name",tracking=True)
    todo_task_id=fields.Many2one('todo.task')
    estimated_time = fields.Date(string="Estimated Time", tracking=True)
    total_hours=fields.Float(string="Total Hours",tracking=True)




















