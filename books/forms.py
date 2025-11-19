from django import forms
from .models import Book, Order, Review


class FeedbackForm(forms.Form):
    FEEDBACK_CHOICES = [
        ('Borrow', 'Borrow'),
        ('Purchase', 'Purchase'),
        ('Recommend to others', 'Recommend to others'),
        ('No interest', 'No interest'),
    ]
    feedback = forms.MultipleChoiceField(
        choices=FEEDBACK_CHOICES,
        widget=forms.CheckboxSelectMultiple
    )


class SearchForm(forms.Form):
    name = forms.CharField(label='Your Name', required=False)

    category = forms.ChoiceField(
        label='Select a category:',
        choices=[],
        required=False
    )

    max_price = forms.DecimalField(
        label='Maximum price:',
        required=True,
        max_digits=7,
        decimal_places=2
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Map from code -> human label from the Book model
        cat_labels = dict(getattr(Book, 'CATEGORY_CHOICES', []))

        cats = (
            Book.objects
            .order_by()
            .values_list('category', flat=True)
            .distinct()
        )

        choices = []
        for c in cats:
            if c:
                label = cat_labels.get(c, c)  # fallback to code if somehow missing
                choices.append((c, label))

        if choices:
            choices.insert(0, ('', 'Any category'))

        self.fields['category'].choices = choices

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['books', 'member', 'order_type']
        widgets = {
            'books': forms.CheckboxSelectMultiple(),
            'order_type': forms.RadioSelect,
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['reviewer', 'book', 'rating', 'comments']
        widgets = {
            'book': forms.RadioSelect,   # lab usually wants radio buttons for book
        }
        labels = {
            'reviewer': 'Please enter a valid email',
            'rating': 'Rating: An integer between 1 (worst) and 5 (best)',
        }
