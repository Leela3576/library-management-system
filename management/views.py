from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from datetime import date
from .models import Book, Author, Member, Issue
from .forms import BookForm, AuthorForm, MemberForm, IssueForm

def home(request):
    return render(request, 'management/home.html')

# --- BOOKS ---
@login_required
def book_list(request):
    query = request.GET.get('q')
    books = Book.objects.all()
    if query:
        books = books.filter(Q(title_icontains=query) | Q(authorname_icontains=query))
    return render(request, 'management/book_list.html', {'books': books})

@login_required
def book_add(request):
    form = BookForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'management/book_form.html', {'form': form})

@login_required
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'management/book_form.html', {'form': form})

@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('book_list')

# --- AUTHORS ---
@login_required
def author_add(request):
    form = AuthorForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'management/author_form.html', {'form': form})

# --- MEMBERS ---
@login_required
def member_list(request):
    members = Member.objects.all()
    return render(request, 'management/member_list.html', {'members': members})

@login_required
def member_add(request):
    form = MemberForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('member_list')
    return render(request, 'management/member_form.html', {'form': form})

# --- ISSUE & RETURN ---
@login_required
def issue_book(request):
    form = IssueForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        issue = form.save(commit=False)
        if issue.book.available_copies > 0:
            issue.book.available_copies -= 1
            issue.book.save()
            issue.save()
            return redirect('issued_books')
    return render(request, 'management/issue_form.html', {'form': form})

@login_required
def issued_books(request):
    issues=Issue.objects.filter(returned=False)
    return render(render,'management/issued_books.html',{'issues': issues})

@login_required

def return_book(request, pk):
    issue = get_object_or_404(Issue, pk=pk)
    issue.return_date = date.today()
    issue.returned = True
    issue.calculate_fine()
    issue.book.available_copies += 1
    issue.book.save()
    issue.save()
    return redirect('issued_books')



