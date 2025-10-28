from django import forms
from .models import Book, Author, Issue, Member

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'bio']

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'category', 'total_copies', 'available_copies']

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['user', 'phone', 'address']

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['member', 'book']


