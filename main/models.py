from django.db import models


class Togri(models.Model):
    soz = models.CharField(max_length=50, verbose_name="so'z")

    def __str__(self):
        return self.soz

    class Meta:
        verbose_name = "To'g'ri so'z"
        verbose_name_plural = "To'g'ri so'zlar"


class Notogri(models.Model):
    soz = models.CharField(max_length=50, verbose_name="so'z")
    togri = models.ForeignKey(Togri, on_delete=models.CASCADE)

    def __str__(self):
        return self.soz

    class Meta:
        verbose_name = "Noto'g'ri so'z"
        verbose_name_plural = "Noto'g'ri so'zlar"
