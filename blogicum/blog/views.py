from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


def published_posts(posts=Post.objects):
    return posts.select_related('author', 'category', 'location').filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )


def index(request):
    return render(request, 'blog/index.html',
                  {'post_list': published_posts()[:5]})


def post_detail(request, id):
    post = get_object_or_404(published_posts(), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True)
    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': published_posts(category.posts),
    })
