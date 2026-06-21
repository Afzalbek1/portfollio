from django.db import models


class Skill(models.Model):
    name = models.CharField("Nomi", max_length=60)
    level = models.PositiveSmallIntegerField(
        "Daraja (1-5)", default=3,
        help_text="1 - boshlang'ich, 5 - mukammal"
    )
    order = models.PositiveSmallIntegerField("Tartib raqami", default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Ko'nikma"
        verbose_name_plural = "Ko'nikmalar"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField("Nomi", max_length=150)
    description = models.TextField("Tavsifi")
    tech_stack = models.CharField(
        "Texnologiyalar", max_length=200,
        help_text="Masalan: Django, PostgreSQL, Bootstrap"
    )
    image = models.ImageField("Rasm", upload_to="projects/", blank=True, null=True)
    github_url = models.URLField("GitHub havolasi", blank=True)
    live_url = models.URLField("Live demo havolasi", blank=True)
    featured = models.BooleanField("Asosiy sahifada ko'rsatish", default=True)
    created_at = models.DateTimeField("Qo'shilgan sana", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"

    def __str__(self):
        return self.title


class Profile(models.Model):
    """Sayt egasi haqida ma'lumot — faqat 1 ta yozuv bo'lishi kerak."""
    full_name = models.CharField("To'liq ism", max_length=100)
    title = models.CharField("Unvon", max_length=150,
                              help_text="Masalan: Aspiring Backend Developer (Python/Django)")
    bio = models.TextField("O'zi haqida")
    photo = models.ImageField("Profil surati", upload_to="profile/", blank=True, null=True)
    email = models.EmailField("Email")
    phone = models.CharField("Telefon", max_length=30, blank=True)
    location = models.CharField("Manzil", max_length=100, blank=True)
    github_url = models.URLField("GitHub", blank=True)
    linkedin_url = models.URLField("LinkedIn", blank=True)
    telegram_url = models.URLField("Telegram", blank=True)
    cv_file = models.FileField("Rezyume fayli (PDF)", upload_to="cv/", blank=True, null=True)

    class Meta:
        verbose_name = "Profil"
        verbose_name_plural = "Profil"

    def __str__(self):
        return self.full_name
