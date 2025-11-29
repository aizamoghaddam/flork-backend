from django.http import JsonResponse
from django.contrib.auth.models import AnonymousUser
from rest_framework.authtoken.models import Token

# فقط دامنه اصلی فرانت
ALLOWED_ORIGINS = [
    "https://flork.ir",
    "https://www.flork.ir",
]

# مسیرهای Swagger که فقط با ادمین قابل دسترس باشه
SWAGGER_PATHS = [
    "/api/docs/",
    "/api/schema/",
]

class StrictApiAccessMiddleware:
    """
    قوانین دسترسی:
    1. اگر مسیر Swagger بود → فقط توکن ادمین اجازه دارد
       (هدر Authorization یا query parameter token)
    2. اگر توکن اومده → اگر ادمین بود اجازه
    3. اگر درخواست از فرانت اصلی بود → اجازه
    4. بقیه → 404
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        origin = request.headers.get("Origin", "")
        auth = request.headers.get("Authorization", "")

        user = AnonymousUser()
        token_key = None

        # 🔹 بررسی توکن از هدر Authorization
        if auth.startswith("Token "):
            token_key = auth.split()[1]

        # 🔹 بررسی توکن از query parameter (برای مرورگر)
        elif "token" in request.GET:
            token_key = request.GET.get("token")

        # 🔹 اگر توکن معتبر بود، کاربر رو دریافت کن
        if token_key:
            try:
                token = Token.objects.get(key=token_key)
                user = token.user
            except Token.DoesNotExist:
                user = AnonymousUser()

        # 🔹 مسیر Swagger فقط برای ادمین
        if request.path in SWAGGER_PATHS:
            if user.is_authenticated and user.is_superuser:
                return self.get_response(request)
            else:
                return JsonResponse({"detail": "Admin Token Required."}, status=403)

        # 1️⃣ ادمین → اجازه
        if user.is_authenticated and user.is_superuser:
            return self.get_response(request)

        # 2️⃣ درخواست از فرانت اصلی → اجازه
        if origin in ALLOWED_ORIGINS:
            return self.get_response(request)

        # 3️⃣ بقیه → 404
        return JsonResponse({"detail": "URL Not Found."}, status=404)
