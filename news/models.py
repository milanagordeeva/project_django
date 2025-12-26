from django.db import models

class Articles(models.Model):
    title = models.CharField('Название', max_length=50)
    anons = models.CharField('Анонс', max_length=250)
    full_text = models.TextField('Напишите статью')
    date = models.DateField('Дата публикации')

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return f'/news/{self.id}'

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'


class News(models.Model):
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.slug

class NewsTranslation(models.Model):
    LANG_CHOICES = [
        ('en', 'English'),
        ('ru', 'Russian'),
    ]

    news = models.ForeignKey(News, related_name='translations', on_delete=models.CASCADE)
    language = models.CharField(max_length=10, choices=LANG_CHOICES)
    title = models.CharField(max_length=200)
    anons = models.CharField(max_length=300)  # короткий анонс
    content = models.TextField()  # полный текст

    class Meta:
        unique_together = ('news', 'language')

    def __str__(self):
        return f"{self.news.slug} ({self.language})"
