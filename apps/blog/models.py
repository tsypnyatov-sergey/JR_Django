from django.db import models

# Create your models here.
class MyModel(models.Model): #это таблица blog_mymodel
    #атрибут класса - столбец в таблице БД
    # if - создается автоматически
    counter = models.PositiveIntegerField(default = 0)
    name = models.CharField(max_length=100)