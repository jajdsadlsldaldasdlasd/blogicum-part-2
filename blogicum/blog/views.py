"""Страницы публикаций и тематических категорий."""

from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

POSTS_ON_INDEX = 5


def published_posts():
    """Подготовить запрос к доступным читателю публикациям."""
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    ).select_related('author', 'category', 'location').order_by(
        '-pub_date', '-pk'
    )


def index(request):
    """Показать пять последних доступных публикаций."""
    return render(request, 'blog/index.html', {
        'post_list': published_posts()[:POSTS_ON_INDEX],
    })


def post_detail(request, id):
    """Показать доступную публикацию по её номеру или вернуть 404."""
    post = get_object_or_404(published_posts(), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """Показать доступную категорию и её публикации."""
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True
    )
    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': published_posts().filter(category=category),
    })
