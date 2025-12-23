from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name='наименование')
    description = models.TextField(null=True, blank=True, verbose_name='описание')


    def __str__(self):
        return self.name


    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'
        ordering = ['name']


class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name='наименование')
    description = models.TextField(null=True, blank=True, verbose_name='описание')
    image = models.ImageField(upload_to='catalog/photo',
                              null=True, blank=True, verbose_name='фото',
                              help_text='Загрузите фото товара')
    price = models.IntegerField(help_text='цена за покупку')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='дата последнего изменения')

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    is_published = models.BooleanField(
        default=False,
        verbose_name='статус публикации',
        help_text='Отметьте, если продукт опубликован'
    )
    # default=False — продукт по умолчанию НЕ опубликован

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='владелец',
        related_name='products'
    )  # добавляем пользователя, связь «многие к одному»


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'продукт'
        verbose_name_plural = 'продукты'
        ordering = ['name']

        permissions = [
            (
                'can_unpublish_product',
                'Может снимать продукт с публикации'
            ),
        ]
        # Это право позволит:
        # – снимать продукт с публикации
        # – проверять доступ через user.has_perm(...)
        # – назначать его группе «Модератор продуктов»

