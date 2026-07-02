from django.db import models
from django.utils import timezone
from datetime import timedelta

# Create your models here.
class Reservation(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        BORROWED = 'borrowed', 'Borrowed'
        RETURNED = 'returned', 'Returned'
        CANCELLED = 'cancelled', 'Cancelled'
    user = models.ForeignKey('user.CustomUser', on_delete=models.CASCADE, related_name='reservations')
    book = models.ForeignKey('book.Book', on_delete=models.CASCADE, related_name='reservations')
    status = models.CharField(max_length=50, choices=Status.choices, default=Status.PENDING)
    reserved_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(blank=True, null=True)
    returned_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-reserved_at']
        constraints = [
            models.UniqueConstraint(fields=['user', 'book'], name="unique_user_book_reservation")
        ]

    def save(self, *args, **kwargs):
        if not self.due_date:
            self.due_date = timezone.now() + timedelta(days=14)
        if self.status == self.Status.BORROWED and self.returned_at is None:
            self.due_date = timezone.now() + timedelta(days=14)
        if self.status == self.Status.RETURNED and not self.returned_at:
            self.returned_at = timezone.now()

        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.user} -> {self.book} ({self.status})'