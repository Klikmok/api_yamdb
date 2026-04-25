from django.contrib import admin
from reviews.models import (
    Title, Review, Comments,
    Category, Genre
)


# class PostAdmin(admin.ModelAdmin):
#     list_display = ('pk', 'text', 'pub_date', 'author')
#     search_fields = ('text',)
#     list_filter = ('pub_date',)
#     empty_value_display = '-пусто-'


admin.site.register(Title)
admin.site.register(Review)
admin.site.register(Category)
admin.site.register(Genre)
admin.site.register(Comments)
