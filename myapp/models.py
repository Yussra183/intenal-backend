













# from django.db import models
# from django.contrib.auth.models import AbstractUser

# # ----------------------------
# # Custom User Model
# # ----------------------------
# class User(AbstractUser):
#     ROLE_CHOICES = [
#         ("researcher", "Researcher"),
#         ("headOfDivision", "Head of Division"),
#         ("headOfDepartment", "Head of Department"),
#         ("director", "Director"),
#     ]
#     role = models.CharField(max_length=30, choices=ROLE_CHOICES, default="researcher")

#     def __str__(self):
#         return f"{self.username} ({self.role})"

from django.db import models
from django.contrib.auth.models import AbstractUser

# ----------------------------
# Custom User
# ----------------------------
class User(AbstractUser):
    ROLE_CHOICES = [
        ("researcher", "Researcher"),
        ("headOfDivision", "Head of Division"),
        ("headOfDepartment", "Head of Department"),
        ("director", "Director"),
    ]
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, default="researcher")

    def __str__(self):
        return f"{self.username} ({self.role})"



# ----------------------------
# # Proposal Model
# # ----------------------------
# class Proposal(models.Model):
#     STATUS_CHOICES = [
#         ("Pending", "Pending"),
#         ("Approved", "Approved"),
#         ("Rejected", "Rejected"),
#     ]

#     title = models.CharField(max_length=200)
#     type = models.CharField(max_length=100)
#     description = models.TextField(blank=True, null=True)
#     status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending")
#     researcher = models.ForeignKey(User, on_delete=models.CASCADE, related_name="proposals")
#     pdf = models.FileField(upload_to="proposals/", blank=True, null=True)
#     final_report = models.FileField(upload_to="final_reports/", blank=True, null=True)
#     submitted_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.title} - {self.researcher.username}"


# ----------------------------
# Proposal Model
# ----------------------------
# class Proposal(models.Model):
#     STATUS_CHOICES = [
#         ("Pending HOD", "Pending Head of Division"),
#         ("Pending HoDept", "Pending Head of Department"),
#         ("Approved", "Approved"),
#         ("Rejected", "Rejected"),
#         ("Final Submitted", "Final Submitted"),
#         ("Cleared", "Cleared"),
#     ]
#     title = models.CharField(max_length=200)
#     type = models.CharField(max_length=100)
#     description = models.TextField(blank=True, null=True)
#     status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending HOD")
#     researcher = models.ForeignKey(User, on_delete=models.CASCADE, related_name="proposals")
#     pdf = models.FileField(upload_to="proposals/", blank=True, null=True)
#     final_report = models.FileField(upload_to="final_reports/", blank=True, null=True)
#     submitted_at = models.DateTimeField(auto_now_add=True)
#     modified_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return f"{self.title} - {self.researcher.username}"

class Proposal(models.Model):
    STATUS_CHOICES = [
        ("Pending HOD", "Pending Head of Division"),
        ("Pending HoDept", "Pending Head of Department"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
        ("Final Submitted", "Final Submitted"),
        ("Cleared", "Cleared"),
    ]
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending HOD")
    researcher = models.ForeignKey(User, on_delete=models.CASCADE, related_name="proposals", null=True, blank=True)
    pdf = models.FileField(upload_to="proposals/", blank=True, null=True)
    final_report = models.FileField(upload_to="final_reports/", blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.title} - {self.researcher.username}"

# ----------------------------
# Notification Model
# ----------------------------
# class Notification(models.Model):
#     NOTIFICATION_TYPES = [
#         ("Info", "Info"),
#         ("Warning", "Warning"),
#         ("Alert", "Alert"),
#     ]

#     user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
#     title = models.CharField(max_length=100)
#     type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
#     comment = models.TextField(blank=True, null=True)
#     time = models.DateTimeField(auto_now_add=True)
#     read = models.BooleanField(default=False)

#     def __str__(self):
#         return f"{self.title} ({self.user.username})"



# ----------------------------
# Notification Model
# ----------------------------
class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ("Info", "Info"),
        ("Warning", "Warning"),
        ("Alert", "Alert"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
    title = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    comment = models.TextField(blank=True, null=True)
    time = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.user.username})"



# ----------------------------
# Assignment Model
# ----------------------------
class Assignment(models.Model):
    researcher = models.ForeignKey(User, on_delete=models.CASCADE, related_name="assignments")
    project = models.CharField(max_length=200)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.project} assigned to {self.researcher.username}"





from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Proposal(models.Model):
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, default="Pending")
    researcher = models.ForeignKey(User, on_delete=models.CASCADE, related_name="proposals")
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Main Document model
# class Document(models.Model):
#     DOCUMENT_TYPE_CHOICES = [
#         ("proposal", "Proposal Document"),
#         ("final", "Final Report"),
#         ("general", "General Document"),
#     ]
#     proposal = models.ForeignKey(Proposal, on_delete=models.CASCADE, related_name="documents", blank=True, null=True)
#     title = models.CharField(max_length=200)
#     file = models.FileField(upload_to="documents/")
#     uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
#     type = models.CharField(max_length=20, choices=DOCUMENT_TYPE_CHOICES, default="general")
#     uploaded_at = models.DateTimeField(auto_now_add=True)
#     read_only = models.BooleanField(default=False)  # For documents researcher can only view

#     def __str__(self):
#         return f"{self.title} ({self.type})"


# Document Model
# ----------------------------
class Document(models.Model):
    DOCUMENT_TYPE_CHOICES = [
        ("proposal", "Proposal Document"),
        ("final", "Final Report"),
        ("general", "General Document"),
    ]
    proposal = models.ForeignKey(Proposal, on_delete=models.CASCADE, related_name="documents", blank=True, null=True)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="documents/")
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    type = models.CharField(max_length=20, choices=DOCUMENT_TYPE_CHOICES, default="general")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    read_only = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.type})"







from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Template(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to="templates/")  # PDF file
    required = models.BooleanField(default=True)      # researcher lazima aione

    def __str__(self):
        return self.name

    @property
    def url(self):
        if self.file:
            return self.file.url
        return ""


class TemplateView(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="template_views")
    template = models.ForeignKey(Template, on_delete=models.CASCADE, related_name="views")
    viewed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "template")  # user asihesabiwe mara mbili

    def __str__(self):
        return f"{self.user.username} viewed {self.template.name}"
