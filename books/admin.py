from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import Publisher, Book, Member, Order, Review


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "publisher", "pages", "price", "num_reviews")
    search_fields = ("title", "publisher__name")
    list_filter = ("publisher",)


# Inline editor for Member on the Django User page
class MemberInline(admin.StackedInline):
    model = Member
    can_delete = False
    verbose_name_plural = "Member profile"


# Replace the default User admin with one that shows the Member inline
class CustomUserAdmin(UserAdmin):
    inlines = [MemberInline]


# swap the default registration
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "member", "order_type", "order_date", "total_items")
    filter_horizontal = ("books",)


admin.site.register(Publisher)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("book", "reviewer", "rating", "date")
    list_filter = ("rating", "date", "book")
    search_fields = ("reviewer", "book__title")
