import time
from django.core.cache import cache
from django.http import JsonResponse

class RateLimitMiddleware:
    RATE_LIMIT = 10       # requests
    TIME_WINDOW = 30       # seconds

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip = self.get_client_ip(request)
        cache_key = f"rate_limit:{ip}"

        current_count = cache.get(cache_key, 0)
        print("current_count",current_count)

        if current_count >= self.RATE_LIMIT:
            return JsonResponse({
                "message": "Too many requests. Please try later."
            }, status=429)

        # Atomic increment
        if current_count == 0:
            cache.set(cache_key, 1, timeout=self.TIME_WINDOW)
        else:
            cache.incr(cache_key)

        return self.get_response(request)

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')
