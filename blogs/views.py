from django.shortcuts import render, get_object_or_404
from rest_framework import generics
from.models import Blogs, Comments
from .seralizers import BlogsSerializers, CommentSerializer
from rest_framework import permissions
# Create your views here.

class BlogListCreateView(generics.ListCreateAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializers
    permission_classes = [permissions.IsAdminUser]


    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)



class BlogDetailViews(generics.RetrieveAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializers
    lookup_field = 'slug'

    def get_permissions(self):
        if self.request == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class LatestBlogView(generics.ListAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializers
    permission_classes = [permissions.AllowAny]


class BlogUpdateView(generics.UpdateAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializers
    lookup_field = 'slug'

    permission_classes = [permissions.IsAdminUser]


class BlogDeleteView(generics.DestroyAPIView):
    queryset = Blogs.objects.all()
    serializer_class = BlogsSerializers
    lookup_field = 'slug'
    permission_classes = [permissions.IsAdminUser]



class BlogCommentsView(generics.ListAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        blog = get_object_or_404(Blogs, slug=self.kwargs['slug'])
        return blog.comments.filter(parent__isnull=True)


class AddCommentView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        blog = get_object_or_404(Blogs, slug=self.kwargs['slug'])
        serializer.save(user=self.request.user, blog=blog)


class ReplyToCommentView(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        parent_comment = get_object_or_404(Comments, id=self.kwargs['id'])
        serializer.save(
            user=self.request.user,
            blog=parent_comment.blog,
            parent=parent_comment
        )

class DeleteCommentView(generics.DestroyAPIView):
    queryset = Comments.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_destroy(self, instance):
        user = self.request.user
        if user == instance.user or user.is_staff:
            instance.delete()
        else:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("شما اجازه حذف این کامنت را ندارید.")