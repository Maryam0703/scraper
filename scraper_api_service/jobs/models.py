from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=50,unique=True)

    def __str__(self):
        return self.name

class Job(models.Model):
    title = models.CharField(max_length=100, null=False,blank=False)
    company = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    salary = models.CharField(max_length=50,null=True, blank=True)
    skills = models.ManyToManyField(Skill,related_name='jobs', blank=True)
    url=models.URLField(unique=True)
    posted_at = models.DateTimeField(null=True, blank=True)
    scraped_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title


