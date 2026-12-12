"""Модели публикаций, категорий и местоположений."""

from django.conf import settings
from django.db import models


class PublishedModel(models.Model):
    """Общие поля для объектов блога."""

    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.',
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        """Общие поля наследуются без создания отдельной таблицы."""

        abstract = True


class Category(PublishedModel):
    """Тематическая категория с уникальным адресом."""

    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    slug = models.SlugField(
        'Идентификатор',
        unique=True,
        help_text=(
            'Идентификатор страницы для URL; '
            'разрешены символы латиницы, цифры, дефис и подчёркивание.'
        ),
    )

    class Meta:
        """Названия категории в панели администратора."""

        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        """Вернуть заголовок категории."""
        return self.title


class Location(PublishedModel):
    """Географическая метка публикации."""

    name = models.CharField('Название места', max_length=256)

    class Meta:
        """Названия местоположения в панели администратора."""

        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        """Вернуть название места."""
        return self.name


class Post(PublishedModel):
    """Публикация с автором, категорией и необязательным местом."""

    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        help_text=(
            'Если установить дату и время в будущем — '
            'можно делать отложенные публикации.'
        ),
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации',
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Местоположение',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Категория',
    )

    class Meta:
        """Названия публикации в панели администратора."""

        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'

    def __str__(self):
        """Вернуть заголовок публикации."""
        return self.title
