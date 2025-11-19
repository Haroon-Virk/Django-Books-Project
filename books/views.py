from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Order, Review, Member
from .forms import FeedbackForm, SearchForm, OrderForm,  ReviewForm
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from django.db.models import Avg  # for average rating later
import random
from django.utils import timezone

def index(request):
    booklist = Book.objects.all().order_by('id')[:10]

    # Read last_login from the session (set when user logs in)
    last_login = request.session.get('last_login')

    if last_login:
        login_message = f"Your last login was at: {last_login}"
    else:
        # Session expired or user never logged in
        login_message = "Your last login was more than one hour ago."

    context = {
        'booklist': booklist,
        'last_login': last_login,
        'login_message': login_message,
    }
    return render(request, 'books/index.html', context)



def about(request):
    # Try to read the lucky number cookie
    lucky = request.COOKIES.get('lucky_num')

    if lucky is None:
        # No cookie yet; generate a new random number between 1 and 100
        lucky = random.randint(1, 100)

    # Render the template and set the cookie (5 minutes = 300 seconds)
    response = render(request, 'books/about.html', {'mynum': lucky})
    response.set_cookie('lucky_num', lucky, max_age=300)

    return response


def detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'books/detail.html', {'book': book})

    return render(request, 'books/detail.html', {'book': book})

def getFeedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            choices = form.cleaned_data['feedback']  # this is a list
            return render(request, 'books/fb_results.html', {'choices': choices})
    else:
        form = FeedbackForm()
    return render(request, 'books/feedback.html', {'form': form})



def findbooks(request):
    if request.method == 'POST':
        form = SearchForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name') or ''
            category = form.cleaned_data.get('category')      # may be '' if not chosen
            max_price = form.cleaned_data['max_price']

            qs = Book.objects.filter(price__lte=max_price)
            if category:
                qs = qs.filter(category=category)

            booklist = qs.order_by('title')
            return render(request, 'books/results.html', {
                'name': name,
                'booklist': booklist,
                'max_price': max_price,
                'category': category,
            })
        return HttpResponse('Invalid data')
    else:
        form = SearchForm()
        return render(request, 'books/findbooks.html', {'form': form})
    
def place_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            # Create Order but delay M2M saving
            order = form.save(commit=False)
            order.save()
            form.save_m2m()  # ensures selected books are linked to this order

            # Handle BORROW type: add selected books to member.borrowed_books
            if order.order_type == Order.OrderType.BORROW:
                member = order.member
                for b in order.books.all():
                    member.borrowed_books.add(b)

            books = order.books.all()
            return render(request, 'books/order_response.html', {
                'order': order,
                'books': books,
            })
        else:
            return render(request, 'books/place_order.html', {'form': form})
    else:
        form = OrderForm()
        return render(request, 'books/place_order.html', {'form': form})

def review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            rating = form.cleaned_data['rating']

            # Enforce 1–5 range
            if 1 <= rating <= 5:
                review = form.save()

                # increment num_reviews on the related book
                book = review.book
                book.num_reviews = (book.num_reviews or 0) + 1
                book.save()

                # after successful review, go back to home (per lab)
                return redirect('books:index')
            else:
                error = 'You must enter a rating between 1 and 5!'
                return render(request, 'books/review.html', {
                    'form': form,
                    'error': error,
                })
        else:
            return render(request, 'books/review.html', {'form': form})
    else:
        form = ReviewForm()
        return render(request, 'books/review.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')  # safer get()
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)

        if user:
            if user.is_active:
                login(request, user)

                # Store last_login in the session and set expiry to 1 hour
                request.session['last_login'] = str(timezone.now())
                request.session.set_expiry(3600)  # 3600 seconds = 1 hour

                return HttpResponseRedirect(reverse('books:index'))
            else:
                return HttpResponse('Your account is disabled.')
        else:
            return HttpResponse('Invalid login details.')
    else:
        return render(request, 'books/login.html')

    
@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('books:index'))

@login_required
def chk_reviews(request, book_id):
    user = request.user

    # ✅ Check if this User has a matching Member row (same PK)
    try:
        member = Member.objects.get(pk=user.pk)
    except Member.DoesNotExist:
        # Not a Member
        context = {
            'book': None,
            'is_member': False,
            'message': 'You are not a registered member!',
        }
        return render(request, 'books/check_reviews.html', context)

    # If we get here, user *is* a Member
    book = get_object_or_404(Book, pk=book_id)
    reviews = Review.objects.filter(book=book)

    if reviews.exists():
        avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
        context = {
            'book': book,
            'is_member': True,
            'has_reviews': True,
            'avg_rating': avg_rating,
        }
    else:
        context = {
            'book': book,
            'is_member': True,
            'has_reviews': False,
            'message': 'No reviews submitted yet for this book.',
        }

    return render(request, 'books/check_reviews.html', context)

