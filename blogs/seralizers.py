from rest_framework import serializers
from .models import Blogs, Comments

class BlogsSerializers(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    class Meta:
        model = Blogs
        fields = ['id','title','slug','content','image','author','is_published', 'create_at', 'update_at', "author_name"]

        read_only_fields = ['slug', 'created_at', 'updated_at', 'author']


class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comments
        fields = ['id', 'user', 'content', 'created_at', 'replies', 'parent']

    def get_replies(self, obj):
        replies = obj.replies.all()
        return CommentSerializer(replies, many=True).data