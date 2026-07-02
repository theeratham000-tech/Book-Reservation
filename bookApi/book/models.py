from django.db import models

# Create your models here.
class Book(models.Model):
    isbn = models.CharField(max_length=13, unique=True)
    title = models.CharField(max_length=50)
    authors = models.ForeignKey('author.Author', on_delete=models.CASCADE)
    tags = models.ManyToManyField('tag.Tag', related_name='books')
    publisher = models.CharField(max_length=50, blank=True)
    published_date = models.DateField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    cover_img = models.ImageField(upload_to="covers/", blank=True)
    copies = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['title']
    
    def __str__(self):
        return self.title
    
    @property
    def is_available(self):
        return self.copies > 0