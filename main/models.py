from django.db import models

from django.utils.translation import gettext_lazy as _

class Article(models.Model):
    title = models.CharField(_("Title"), max_length=200)
    content = models.TextField(_("Content"))




