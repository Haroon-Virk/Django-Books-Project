# books/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone 

class Publisher(models.Model):
    name = models.CharField(max_length=100)
    website = models.URLField()
    city = models.CharField(max_length=50)
    country = models.CharField(max_length=40, default="Canada")
    def __str__(self):
        return f"{self.name} ({self.city}, {self.country})"

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('S', 'Science & Tech'), ('F','Fiction'), ('B','Biography'), ('T',"Travel")
    ]
    num_reviews = models.PositiveIntegerField(default=0)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20)  # or choices=CATEGORY_CHOICES
    pages = models.PositiveIntegerField(default=0)   # <-- keep ONLY this one
    price = models.DecimalField(max_digits=7, decimal_places=2)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    def __str__(self):
        return f"{self.title} – {self.publisher.name}"

class Member(User):
    class Status(models.IntegerChoices):
        REGULAR = 1, "Regular member"
        PREMIUM = 2, "Premium Member"
        GUEST = 3, "Guest Member"

    status = models.IntegerField(choices=Status.choices, default=Status.REGULAR)
    address = models.CharField(max_length=300, blank=True, null=True)
    city = models.CharField(max_length=20, default="Windsor")
    province = models.CharField(max_length=2, default="ON")
    last_renewal = models.DateField(default=timezone.now)
    auto_renew = models.BooleanField(default=True)
    borrowed_books = models.ManyToManyField(Book, blank=True)

    def __str__(self):
        return f"{self.username} ({self.get_status_display()})"

    class Meta:
        verbose_name = "Member"              # singular label in Admin
        verbose_name_plural = "Members"     # plural label in Admin


class Order(models.Model):
    class OrderType(models.IntegerChoices):
        PURCHASE = 0, "Purchase"
        BORROW = 1, "Borrow"
    books = models.ManyToManyField(Book)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    order_type = models.IntegerField(choices=OrderType.choices, default=OrderType.BORROW)
    order_date = models.DateField(default=timezone.now)
    def total_items(self):
        return self.books.count()
    def __str__(self):
        return f"Order #{self.pk} by {self.member.username} on {self.order_date}"

class Review(models.Model):
    reviewer = models.EmailField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField()
    comments = models.TextField(blank=True)
    date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"Review for {self.book.title} by {self.reviewer}"
