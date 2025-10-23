from django.db import models



class Department(models.Model):
    name = models.CharField(max_length = 60)
    location = models.CharField(max_length=100)
    semester = models.IntegerField()

    def __str__(self):
        return self.name
    


class Learning(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name
    


class Student(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    email = models.EmailField(unique = True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    learnings = models.ManyToManyField(Learning)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    enrollment_date = models.DateField()

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
    

