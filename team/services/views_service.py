from rest_framework import permissions


class Permissions:
    @staticmethod
    def get_permission(method):
        if method == 'POST':
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]