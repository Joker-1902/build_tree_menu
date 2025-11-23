from django.db import models

class MenuItem(models.Model):
    title = models.CharField(max_length=25, verbose_name='Название пункта')
    url = models.CharField(max_length=100, null=True, blank=True, verbose_name='URL')
    named_url = models.CharField(max_length=100, null=True, blank=True, verbose_name='Named URL')
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null = True,
        blank= True,
        related_name='children',
        verbose_name='Родительский пункт'
    )
    menu_name = models.CharField(max_length=30, verbose_name='Название меню')
    class Meta:
        verbose_name = "Пункт меню"
        verbose_name_plural = "Пункты меню"

    def __str__(self):
        return self.title
    