import uuid
from django.db import models
from django.utils import timezone

class RefreshToken(models.Model):
    # ... existing fields ...
    token_family = models.UUIDField(default=uuid.uuid4, editable=False)
    rotated_at = models.DateTimeField(null=True, blank=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)

    def is_rotated(self):
        return self.rotated_at is not None