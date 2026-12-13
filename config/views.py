from django.core.paginator import Paginator
from django.db.models import F
from django.shortcuts import get_object_or_404, render

from .models import blog


def home(request):
    posts = blog.objects.select_related("author__userinfo")
    context = {
        "page_obj": Paginator(posts, 7).get_page(request.GET.get("page")),
        "popular": blog.objects.order_by("-view_count")[:5],
    }
    return render(request, "index1.html", context)


def about(request):
    return render(request, "aboutme.html")


def content(request, pk):
    post = get_object_or_404(blog, pk=pk)
    blog.objects.filter(pk=post.pk).update(view_count=F("view_count") + 1)
    post.refresh_from_db(fields=["view_count"])
    more = blog.objects.exclude(pk=post.pk)[:3]
    return render(request, "content.html", {"info": post, "more": more})
