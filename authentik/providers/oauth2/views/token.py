from django.utils import timezone
from datetime import timedelta

GRACE_PERIOD = timedelta(seconds=30)

def refresh_token_view(request, refresh_token):
    if refresh_token.is_rotated():
        if refresh_token.rotated_at > timezone.now() - GRACE_PERIOD:
            # Return the child token generated during the initial rotation
            return get_child_token(refresh_token)
        else:
            # Breach detected: Revoke the entire family
            RefreshToken.objects.filter(token_family=refresh_token.token_family).delete()
            raise InvalidGrantError("Refresh token has already been used.")
    # ... proceed with normal rotation ...