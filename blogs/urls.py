from django.urls import path, include
from .views import *

app_name = "blogs"

urlpatterns = [
    path("", BlogListCreateView.as_view(), name="blog-list"),

    path("<slug:slug>/", BlogDetailViews.as_view(), name="blog-detail"),
    path("<slug:slug>/update/", BlogUpdateView.as_view(), name="blog-update"),
    path("<slug:slug>/delete/", BlogDeleteView.as_view(), name="blog-delete"),

    # Comments
    path("<slug:slug>/comments/", BlogCommentsView.as_view(), name="blog-comments"),
    path("<slug:slug>/comments/add/", AddCommentView.as_view(), name="comment-add"),

    path("comments/<int:id>/reply/", ReplyToCommentView.as_view(), name="comment-reply"),
    path("comments/<int:pk>/delete/", DeleteCommentView.as_view(), name="comment-delete"),
]
