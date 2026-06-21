from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Post(models.Model):
    title = models.CharField("Sarlavha", max_length=200)
    slug = models.SlugField("URL", max_length=220, unique=True, blank=True)
    summary = models.CharField("Qisqacha tavsif", max_length=300,
                                help_text="Maqola ro'yxatida ko'rinadigan qisqa matn")
    content = models.TextField("Maqola matni")
    cover_image = models.ImageField("Muqova rasmi", upload_to="blog/", blank=True, null=True)
    published = models.BooleanField("Chop etilgan", default=True)
    created_at = models.DateTimeField("Yaratilgan sana", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan sana", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:post_detail", kwargs={"slug": self.slug})
