from django.shortcuts import render
from .models import Post, Category
from django.db.models import Q

from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


def index(request):
    """Главная страница с пагинацией"""
    # Получаем все опубликованные посты
    posts_list = Post.objects.filter(published_date__isnull=False).order_by('-published_date')

    # Пагинация - 5 постов на страницу
    paginator = Paginator(posts_list, 5)
    page = request.GET.get('page')

    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        # Если page не integer, показываем первую страницу
        posts = paginator.page(1)
    except EmptyPage:
        # Если page вне диапазона, показываем последнюю страницу
        posts = paginator.page(paginator.num_pages)

    return render(request, 'blog/index.html', {
        'posts': posts
    })


def search_posts(request):
    """Страница поиска с пагинацией"""
    query = request.GET.get('q', '')

    if query:
        # Ищем посты где заголовок ИЛИ содержание содержат запрос
        posts_list = Post.objects.filter(
            (Q(title__icontains=query) | Q(content__icontains=query)) &
            Q(published_date__isnull=False)
        ).order_by('-published_date')
    else:
        posts_list = Post.objects.filter(published_date__isnull=False).order_by('-published_date')

    # Пагинация - 5 постов на страницу
    paginator = Paginator(posts_list, 5)
    page = request.GET.get('page')

    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)

    return render(request, 'blog/search.html', {
        'posts': posts,
        'query': query
    })

from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Category, Comment
from .forms import CommentForm
from django.db.models import Q


# ... ваши существующие функции index и search_posts ...

def post_detail(request, pk):
    """Детальная страница поста с комментариями"""
    post = get_object_or_404(Post, pk=pk)

    # Список одобренных комментариев
    comments = post.approved_comments()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })


def add_comment_to_post(request, pk):
    """Добавление комментария к посту"""
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()
    return render(request, 'blog/add_comment.html', {'form': form})