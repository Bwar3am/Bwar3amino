from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CommentForm, PostForm
from .models import blog


def home(request):
    posts = blog.objects.select_related("author__userinfo")
    query = request.GET.get("q", "").strip()
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(body__icontains=query))
    context = {
        "query": query,
        "page_obj": Paginator(posts, 7).get_page(request.GET.get("page")),
        "popular": blog.objects.order_by("-view_count")[:5],
    }
    return render(request, "index1.html", context)


def about(request):
    return render(request, "aboutme.html")


def content(request, pk):
    post = get_object_or_404(blog, pk=pk)
    initial = {}
    if request.user.is_authenticated:
        initial = {"name": request.user.username, "email": request.user.email}
    form = CommentForm(request.POST or None, initial=initial)
    if request.method == "POST":
        if form.is_valid():
            form.instance.post = post
            form.save()
            messages.success(request, "Thanks! Your comment will appear after approval.")
            return redirect("content", pk=post.pk)
    else:
        blog.objects.filter(pk=post.pk).update(view_count=F("view_count") + 1)
        post.refresh_from_db(fields=["view_count"])
    context = {
        "info": post,
        "more": blog.objects.exclude(pk=post.pk)[:3],
        "comments": post.comments.filter(active=True),
        "form": form,
    }
    return render(request, "content.html", context)


@staff_member_required(login_url="login")
def edit_post(request, pk=None):
    post = get_object_or_404(blog, pk=pk) if pk else blog(author=request.user, time_created=timezone.localtime().time(), date=timezone.localdate())
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("content", pk=post.pk)
    return render(request, "write.html", {"form": form, "post": post})
