# blog/views.py

from django.shortcuts import render
from blog.models import Post, Comment
from django.http import HttpResponseRedirect
from blog.forms import CommentForm

def blog_index(request):
    posts = Post.objects.all().order_by("-created_on")
    context = {
        "posts": posts,
    }
    return render(request, "blog/index_new.html", context)

def blog_category(request, category):
    posts = Post.objects.filter(
        categories__name__contains=category
    ).order_by("-created_on")
    context = {
        "category": category,
        "posts": posts,
    }
    return render(request, "blog/category.html", context)

def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)
    print(f">>>>Post: {post.title}, ID: {post.id}")
    form = CommentForm()
    print(">>>>>>>> inside blog_detail")
    if request.method == "POST":
        print(">>>>>>>> inside blog_detail POST")
        form = CommentForm(request.POST)
        # print(f">>>>>fetched form: {form}")
        if form.is_valid():
            print(f"Form data: {form.cleaned_data}")
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post,
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)
        else:
            print(">>>>Form is not valid")
            print(form.errors)
    comments = Comment.objects.filter(post=post)
    print(f">>>>Comments: {comments.count()} for Post ID: {post.id}")
    context = {
        "post": post,
        "comments": comments,
        "form": CommentForm(),
    }

    return render(request, "blog/article_render.html", context)