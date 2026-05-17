from django.db import models
from django.utils import timezone


class BaseModel(models.Model):

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    is_deleted = models.BooleanField(
        default=False
    )

    deleted_at = models.DateTimeField(
        null=True,
        blank=True
    )


    def soft_delete(self):

        self.is_deleted = True
        self.deleted_at = timezone.now()

        self.save()


    class Meta:

        abstract = True