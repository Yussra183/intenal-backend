


# # from rest_framework import serializers
# # from .models import User, Proposal, Notification, Assignment

# # class UserSerializer(serializers.ModelSerializer):
# #     class Meta:
# #         model = User
# #         fields = ['id', 'username', 'email', 'role', 'first_name', 'last_name']

# # class ProposalSerializer(serializers.ModelSerializer):
# #     researcher = UserSerializer(read_only=True)
# #     researcher_id = serializers.PrimaryKeyRelatedField(
# #         queryset=User.objects.all(), source='researcher', write_only=True
# #     )

#     # class Meta:
#     #     model = Proposal
#     #     fields = ['id', 'title', 'type', 'description', 'status', 'researcher', 'researcher_id', 'pdf', 'final_report', 'submitted_at']

# # class NotificationSerializer(serializers.ModelSerializer):
# #     user = UserSerializer(read_only=True)
# #     user_id = serializers.PrimaryKeyRelatedField(
# #         queryset=User.objects.all(), source='user', write_only=True
# #     )

#     # class Meta:
#     #     model = Notification
#     #     fields = ['id', 'user', 'user_id', 'title', 'type', 'comment', 'time', 'read']

# class AssignmentSerializer(serializers.ModelSerializer):
#     researcher = UserSerializer(read_only=True)
#     researcher_id = serializers.PrimaryKeyRelatedField(
#         queryset=User.objects.all(), source='researcher', write_only=True
#     )

#     class Meta:
#         model = Assignment
#         fields = ['id', 'researcher', 'researcher_id', 'project', 'date']




















# from rest_framework import serializers
# from .models import Proposal, Document
# from django.contrib.auth import get_user_model

# User = get_user_model()

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["id", "username", "email", "role"]

# class DocumentSerializer(serializers.ModelSerializer):
#     uploaded_by = UserSerializer(read_only=True)

#     class Meta:
#         model = Document
#         fields = ["id", "title", "file", "type", "uploaded_by", "uploaded_at", "read_only", "proposal"]

# class ProposalSerializer(serializers.ModelSerializer):
#     documents = DocumentSerializer(many=True, read_only=True)
#     researcher_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source="researcher", write_only=True)

#     class Meta:
#         model = Proposal
#         fields = ["id", "title", "type", "description", "status", "researcher", "researcher_id", "submitted_at", "documents"]






# from rest_framework import serializers
# from .models import Template, TemplateView

# class TemplateSerializer(serializers.ModelSerializer):
#     url = serializers.ReadOnlyField(source="url")

#     class Meta:
#         model = Template
#         fields = ["id", "name", "description", "file", "url", "required"]


# class TemplateViewSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TemplateView
#         fields = ["id", "template", "viewed_at"]
#         read_only_fields = ["id", "viewed_at"]

#     def create(self, validated_data):
#         user = self.context["request"].user
#         return TemplateView.objects.create(user=user, **validated_data)








# from rest_framework import serializers
# from .models import User, Proposal, Document, Notification

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["id", "username", "email", "role"]


# class DocumentSerializer(serializers.ModelSerializer):
#     uploaded_by = UserSerializer(read_only=True)

#     class Meta:
#         model = Document
#         fields = ["id", "title", "file", "type", "uploaded_by", "uploaded_at", "read_only", "proposal"]


# class ProposalSerializer(serializers.ModelSerializer):
#     documents = DocumentSerializer(many=True, read_only=True)
#     researcher_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source="researcher", write_only=True)
#     researcher = UserSerializer(read_only=True)

#     class Meta:
#         model = Proposal
#         fields = ["id", "title", "type", "description", "status", "researcher", "researcher_id",
#                   "pdf", "final_report", "submitted_at", "modified_at", "documents"]


# class NotificationSerializer(serializers.ModelSerializer):
#     user = UserSerializer(read_only=True)
#     user_id = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), source="user", write_only=True)

#     class Meta:
#         model = Notification
#         fields = ["id", "user", "user_id", "title", "type", "comment", "time", "read"]


























from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Proposal, Document, Notification, Assignment, Template, TemplateView

User = get_user_model()


# ----------------------------
# User Serializer
# ----------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "role", "first_name", "last_name"]


# ----------------------------
# Document Serializer
# ----------------------------
class DocumentSerializer(serializers.ModelSerializer):
    uploaded_by = UserSerializer(read_only=True)

    class Meta:
        model = Document
        fields = ["id", "title", "file", "type", "uploaded_by", "uploaded_at", "read_only", "proposal"]


# ----------------------------
# Proposal Serializer
# ----------------------------
class ProposalSerializer(serializers.ModelSerializer):
    documents = DocumentSerializer(many=True, read_only=True)
    researcher = UserSerializer(read_only=True)
    researcher_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="researcher", write_only=True
    )

    class Meta:
        model = Proposal
        fields = [
            "id",
            "title",
            "type",
            "description",
            "status",
            "researcher",
            "researcher_id",
            "pdf",
            "final_report",
            "submitted_at",
            "modified_at",
            "documents",
        ]




from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Proposal
from .serializers import ProposalSerializer

class ProposalViewSet(viewsets.ModelViewSet):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Default queryset ni yote
        return Proposal.objects.all()

    @action(detail=False, methods=['get'])
    def available(self, request):
        # Return proposals that are available (not yet in my researches)
        proposals = Proposal.objects.filter(status="Available")
        serializer = ProposalSerializer(proposals, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def my_researches(self, request):
        # Return proposals of current user
        proposals = Proposal.objects.filter(researcher=request.user)
        serializer = ProposalSerializer(proposals, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def submit_available(self, request, pk=None):
        # Move available proposal to my researches
        proposal = self.get_object()
        proposal.researcher = request.user
        proposal.status = "In Progress"
        proposal.save()
        serializer = ProposalSerializer(proposal)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ----------------------------
# Notification Serializer
# ----------------------------
class NotificationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="user", write_only=True
    )

    class Meta:
        model = Notification
        fields = ["id", "user", "user_id", "title", "type", "comment", "time", "read"]


# ----------------------------
# Assignment Serializer
# ----------------------------
class AssignmentSerializer(serializers.ModelSerializer):
    researcher = UserSerializer(read_only=True)
    researcher_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="researcher", write_only=True
    )

    class Meta:
        model = Assignment
        fields = ["id", "researcher", "researcher_id", "project", "date"]


# ----------------------------
# Template Serializer
# ----------------------------
class TemplateSerializer(serializers.ModelSerializer):
    url = serializers.ReadOnlyField(source="url")

    class Meta:
        model = Template
        fields = ["id", "name", "description", "file", "url", "required"]


# ----------------------------
# Template View Serializer
# ----------------------------
class TemplateViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemplateView
        fields = ["id", "template", "viewed_at"]
        read_only_fields = ["id", "viewed_at"]

    def create(self, validated_data):
        user = self.context["request"].user
        return TemplateView.objects.create(user=user, **validated_data)
