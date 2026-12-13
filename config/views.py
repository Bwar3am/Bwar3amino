from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import F, Sum
from django.shortcuts import get_object_or_404, render

from .models import blog


def home(request):
    posts = blog.objects.all()
    page_obj = Paginator(posts, 4).get_page(request.GET.get("page"))
    context = {
        "page_obj": page_obj,
        "mvp": blog.objects.order_by("-view_count").first(),
        "fvp": blog.objects.order_by("view_count").first(),
        "count": posts.count(),
        "total_views": posts.aggregate(total=Sum("view_count"))["total"] or 0,
        "totalauthors": User.objects.filter(is_superuser=True).count(),
    }
    return render(request, "index1.html", context)


def about(request):
    return render(request, "aboutme.html")


def content(request, pk):
    post = get_object_or_404(blog, pk=pk)
    blog.objects.filter(pk=post.pk).update(view_count=F("view_count") + 1)
    post.refresh_from_db(fields=["view_count"])
    return render(request, "content.html", {"info": post})
