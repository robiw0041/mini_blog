from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/list.html', {'posts': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all().order_by('-created_at')
    return render(request, 'posts/detail.html', {
        'post': post,
        'comments': comments
    })



@login_required
def post_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')

        Post.objects.create(
            title=title,
            content=content,
            author=request.user
        )
        return redirect('post_list')

    return render(request, 'posts/create.html')


@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user == post.author:
        post.delete()

    return redirect('post_list')