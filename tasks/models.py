from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f'{self.name}'


class Task(models.Model):
    project = models.ForeignKey(
        "Project", 
        on_delete=models.CASCADE,
        default=1    
    )
    assigned_to = models.ManyToManyField(
        Employee,
        related_name="task"
    )
    title = models.CharField(max_length=250)
    description = models.TextField()
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # taskDetail_set

class TaskDetail(models.Model):
    task = models.OneToOneField(
        Task, 
        on_delete=models.CASCADE,
        related_name='details'
    )
    assigned_to = models.CharField(max_length=100)
    HIGH = "H"
    MEDIUM = "M"
    LOW = "L"
    PRIORITY_OPTIONS = {
        HIGH: "High",
        MEDIUM: "Medium",
        LOW: "Low"
    }
    priority = models.CharField(max_length=1, choices=PRIORITY_OPTIONS, default=LOW)


class Project(models.Model):
    name = models.CharField(max_length=100)
    start_date = models.DateField()