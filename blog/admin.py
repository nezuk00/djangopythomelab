from django.contrib import admin
from .models import Category, Post, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'created_date', 'published_date']
    list_filter = ['category', 'created_date', 'published_date']
    search_fields = ['title', 'content']
    date_hierarchy = 'published_date'

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'post', 'created_date', 'approved_comment']
    list_filter = ['approved_comment', 'created_date']
    search_fields = ['author__username', 'text']
    actions = ['approve_comments']

    def approve_comments(self, request, queryset):
        queryset.update(approved_comment=True)
    approve_comments.short_description = "Одобрить выбранные комментарии"