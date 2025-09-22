from django.db import models
from django.contrib.auth.models import User

# Choices for the 'from_team' and 'to_team' fields
TEAM_CHOICES = [
    ('AMERICAS', 'AMERICAS'),
    ('EMEA', 'EMEA'),
    ('APAC', 'APAC'),
]

# Choices for the 'status' field
STATUS_CHOICES = [
    ('New', 'New'),
    ('Acknowledged', 'Acknowledged'),
]

class HandoverItem(models.Model):
    ticket_number = models.CharField(max_length=50)
    details = models.TextField()
    from_team = models.CharField(max_length=10, choices=TEAM_CHOICES)
    to_team = models.CharField(max_length=10, choices=TEAM_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='New')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_handover_items')
    created_at = models.DateTimeField(auto_now_add=True)
    last_modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Ticket: {self.ticket_number} | Status: {self.status}"

class ChangeLog(models.Model):
    handover_item = models.ForeignKey(HandoverItem, on_delete=models.CASCADE)
    changed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    change_description = models.TextField()

    def __str__(self):
        return f"Change on Ticket {self.handover_item.ticket_number} by {self.changed_by.username}"