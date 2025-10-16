from django import forms
from tasks.models import Task, TaskDetail


# class TaskForm(forms.Form):
#     title = forms.CharField(max_length=250, label='Task title')
#     description = forms.CharField(
#         widget=forms.Textarea, label='Task Description')
#     due_date = forms.DateField(widget=forms.SelectDateWidget, label='Due Date')
#     assigned_to = forms.MultipleChoiceField(
#         widget=forms.CheckboxSelectMultiple, 
#         choices=[], 
#         label="Assigned To"
#     )


#     def __init__(self, *args, **kwargs):
#         # print(args,kwargs)
#         employees = kwargs.pop("employees", [])
        
#         super().__init__(*args, **kwargs)
#         self.fields['assigned_to'].choices = [(emp.id, emp.name) for emp in employees]



class StyledFormMixin:
    """Mixin widget"""
    def __init__(self, *arg, **kwarg):
        super().__init__(*arg, **kwarg)
        self.apply_styled_widgets()

        
    """Mixin to apply style to form fields"""
    default_classes = "border-2 border-gray-300 w-full p-3 rounded-lg shadow-sm focus:outline-none focus:border-rose-500 focus:ring-rose-500"
    def apply_styled_widgets(self):
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({
                    'class': self.default_classes,
                    'placeholder': f'Enter {field.label.lower()}'
                })
                print(field.widget.attrs)
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    'class': self.default_classes,
                    'placeholder': f'Enter {field.label.lower()}',
                    'row':5
                })
            elif isinstance(field.widget, forms.SelectDateWidget):
                print('Inside data')
                field.widget.attrs.update({
                    'class': self.default_classes
                })
            elif isinstance(field.widget, forms.CheckboxSelectMultiple):
                print('Inside checkbox')
                field.widget.attrs.update({
                    'class': 'space-y-2'
                })
            # elif isinstance(field.widget, forms.PasswordInput):
            #     field.widget.attrs.update({
            #         'class':self.default_classes
            #     })
            else:
                print('Printing inside else')
                field.widget.attrs.update({
                    "class": self.default_classes
                })



class TaskModelForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'assigned_to']
        # exclude = ['project', 'is_completed', 'created_at', 'updated_at']
        widgets = {
            'title': forms.TextInput(attrs={}),
            'description': forms.Textarea(attrs={}),
            'due_date': forms.SelectDateWidget(attrs={}),
            'assigned_to': forms.CheckboxSelectMultiple(attrs={})
        }
        
        

    # """Mixin widget"""
    # def __init__(self, *arg, **kwarg):
    #     super().__init__(*arg, **kwarg)
    #     self.apply_styled_widgets()


class TaskDetailModelForm(StyledFormMixin,forms.ModelForm):
    class Meta:
        model = TaskDetail
        fields = ['priority', 'notes']

    # def __init__(self, *arg, **kwarg):
    #     super().__init__(*arg, **kwarg)
    #     self.apply_styled_widgets()