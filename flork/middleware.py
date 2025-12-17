#from django.http import HttpResponseNotFound
#import re

#ALLOWED_ORIGINS = [
#    re.compile(r'^https?://([a-z0-9-]+\.)*flork\.ir(:\d+)?$'),
 #   re.compile(r'^https?://(www\.)?flork\.ir(:\d+)?$'),
 #   re.compile(r'^http://localhost(:\d+)?$'),
#    re.compile(r'^http://127\.0\.0\.1(:\d+)?$'),
#]

#class AllowlistOriginMiddleware:
#    def __init__(self, get_response):
#        self.get_response = get_response
#
#    def _origin_allowed(self, origin):
#        if not origin:
#            return False
#        for patt in ALLOWED_ORIGINS:
#            if patt.match(origin):
#                return True
#        return False
#
#    def __call__(self, request):
#        path = request.path
#
        # مسیرهای آزاد (بدون چک Origin)
#        SAFE_PATHS = [
#            '/admin/',
#            '/super-schema-9sdh29/',
#            '/super-docs-9sdh29/',
#        ]
#
#        if any(path.startswith(p) for p in SAFE_PATHS):
#            return self.get_response(request)

#        origin = request.META.get('HTTP_ORIGIN') or request.META.get('HTTP_REFERER')
#
#        if not self._origin_allowed(origin):
#            return HttpResponseNotFound("404 Not Found")
#
#        return self.get_response(request)


from django.http import HttpResponseNotFound
import re

ALLOWED_ORIGINS = [
    re.compile(r'^https?://([a-z0-9-]+\.)*flork\.ir(:\d+)?$'),
    re.compile(r'^http://localhost(:\d+)?$'),
    re.compile(r'^http://127\.0\.0\.1(:\d+)?$'),
]

SAFE_PATHS = [
    '/admin/',
    '/super-schema-9sdh29/',
    '/super-docs-9sdh29/',
]


class AllowlistOriginMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def _origin_allowed(self, request):
        origin = request.META.get('HTTP_ORIGIN')
        referer = request.META.get('HTTP_REFERER', '')

        # 🔹 fallback مخصوص Swagger
        if not origin and '/super-docs-9sdh29/' in referer:
            return True

        if not origin:
            return False

        for patt in ALLOWED_ORIGINS:
            if patt.match(origin):
                return True

        return False

    def __call__(self, request):
        path = request.path

        # 🔓 مسیرهای آزاد
        if any(path.startswith(p) for p in SAFE_PATHS):
            return self.get_response(request)

        if not self._origin_allowed(request):
            return HttpResponseNotFound("404 Not Found")

        return self.get_response(request)

