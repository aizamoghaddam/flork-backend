from django.http import JsonResponse
from django.contrib.auth.models import AnonymousUser
from rest_framework.authtoken.models import Token

# فقط دامنه اصلی فرانت
ALLOWED_ORIGINS = [
    "https://flork.ir",
    "https://www.flork.ir",
]

class StrictApiAccessMiddleware:
    """
    قوانین دسترسی:
    1. اگر درخواست از فرانت اصلی بود → اجازه
    2. اگر توکن ارسال شده باشد → فقط اگر ادمین باشد → اجازه
    3. بقیه → 404
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        origin = request.headers.get("Origin", "")
        auth = request.headers.get("Authorization", "")

        user = AnonymousUser()

        # اگر توکن اومده باشه (برای فرانت‌کار لوکال)
        if auth.startswith("Token "):
            token_key = auth.split()[1]
            try:
                token = Token.objects.get(key=token_key)
                user = token.user
            except Token.DoesNotExist:
                user = AnonymousUser()

        # 1️⃣ اگر ادمین بود → اجازه (هرجا باشه، لوکال، پست من، هرچی)
        if user.is_authenticated and user.is_superuser:
            return self.get_response(request)

        # 2️⃣ اگر درخواست از فرانت اصلی اومده بود → بدون توکن هم اجازه
        if origin in ALLOWED_ORIGINS:
            return self.get_response(request)

        # 3️⃣ بقیه → 404 (هکر هیچی نمی‌فهمه)
        return JsonResponse({"detail": "URL Not Found."}, status=404)
