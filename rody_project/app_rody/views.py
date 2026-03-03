from django.shortcuts import render, get_object_or_404
from .models import Article, Category

def index(request):
    category_slug = request.GET.get('category')
    articles = Article.objects.filter(is_active=True)
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        articles = articles.filter(category=category)
    
    categories = Category.objects.filter(parent__isnull=True)
    context = {
        'articles': articles,
        'categories': categories,
        'selected_category': category_slug
    }
    return render(request, 'index.html', context)


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_active=True)
    related_articles = Article.objects.filter(category=article.category, is_active=True).exclude(id=article.id)[:4]
    
    context = {
        'article': article,
        'related_articles': related_articles
    }
    return render(request, 'article_detail.html', context)


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    articles = Article.objects.filter(category=category, is_active=True)
    categories = Category.objects.filter(parent__isnull=True)
    
    context = {
        'articles': articles,
        'category': category,
        'categories': categories,
        'selected_category': slug
    }
    return render(request, 'index.html', context)
