# from rest_framework import viewsets
# from .models import User, Proposal, Notification, Assignment
# from .serializers import UserSerializer, ProposalSerializer, NotificationSerializer, AssignmentSerializer

# class UserViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer

# class ProposalViewSet(viewsets.ModelViewSet):
#     queryset = Proposal.objects.all()
#     serializer_class = ProposalSerializer

# class NotificationViewSet(viewsets.ModelViewSet):
#     queryset = Notification.objects.all()
#     serializer_class = NotificationSerializer

# class AssignmentViewSet(viewsets.ModelViewSet):
#     queryset = Assignment.objects.all()
#     serializer_class = AssignmentSerializer







from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User, Proposal, Notification, Assignment
from .serializers import UserSerializer, ProposalSerializer, NotificationSerializer, AssignmentSerializer

# -------------------------
# CRUD ViewSets
# -------------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

class ProposalViewSet(viewsets.ModelViewSet):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer
    permission_classes = [permissions.IsAuthenticated]

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

# -------------------------
# Custom endpoints
# -------------------------
@api_view(['GET'])
def unread_notifications(request):
    """List all unread notifications"""
    notifications = Notification.objects.filter(read=False)
    serializer = NotificationSerializer(notifications, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def pending_assignments(request):
    """List all pending assignments"""
    assignments = Assignment.objects.filter(status='pending')
    serializer = AssignmentSerializer(assignments, many=True)
    return Response(serializer.data)










# views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate

@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    """
    Login API using username and password.
    Returns auth token if successful.
    """
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({'error': 'Username and password required'}, status=400)
    
    user = authenticate(username=username, password=password)
    
    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role,
            }
        })
    else:
        return Response({'error': 'Invalid credentials'}, status=401)




from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_api(request):
    """
    Logout API by deleting the user's token
    """
    request.user.auth_token.delete()
    return Response({'success': 'Logged out successfully'})
























from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Proposal, Document
from .serializers import ProposalSerializer, DocumentSerializer

class ProposalViewSet(viewsets.ModelViewSet):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    # Upload a document
    @action(detail=False, methods=["post"])
    def upload(self, request):
        file = request.FILES.get("file")
        title = request.data.get("title")
        doc_type = request.data.get("type", "general")
        proposal_id = request.data.get("proposal")

        if not file or not title:
            return Response({"error": "Title and file are required"}, status=status.HTTP_400_BAD_REQUEST)

        proposal = Proposal.objects.filter(id=proposal_id).first() if proposal_id else None

        doc = Document.objects.create(
            title=title,
            file=file,
            type=doc_type,
            proposal=proposal,
            uploaded_by=request.user,
            read_only=(doc_type == "general")  # General docs are read-only
        )
        return Response(DocumentSerializer(doc).data, status=status.HTTP_201_CREATED)
    



from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Template, TemplateView
from .serializers import TemplateSerializer, TemplateViewSerializer

class TemplateViewSet(viewsets.ModelViewSet):
    queryset = Template.objects.all()
    serializer_class = TemplateSerializer
    permission_classes = [IsAuthenticated]


class TemplateViewRecordViewSet(viewsets.ModelViewSet):
    queryset = TemplateView.objects.all()
    serializer_class = TemplateViewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # show only views of the logged-in user
        return TemplateView.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=["get"], url_path="status")
    def status(self, request):
        required_ids = set(Template.objects.filter(required=True).values_list("id", flat=True))
        viewed_ids = set(TemplateView.objects.filter(user=request.user).values_list("template_id", flat=True))
        all_viewed = required_ids.issubset(viewed_ids)
        return Response({
            "all_viewed": all_viewed,
            "viewed": list(viewed_ids),
            "remaining": list(required_ids - viewed_ids)
        })























# views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Proposal

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    user = request.user
    total_proposals = Proposal.objects.filter(researcher=user).count()
    research_completed = Proposal.objects.filter(researcher=user, status='Approved').count()
    projects_completed = Proposal.objects.filter(researcher=user, status='Approved').count()
    all_proposals = Proposal.objects.filter(researcher=user).count()

    return Response({
        "total_proposals": total_proposals,
        "research_completed": research_completed,
        "projects_completed": projects_completed,
        "all_proposals": all_proposals,
    })









from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Proposal, Document, Notification
from .serializers import ProposalSerializer, DocumentSerializer

class ProposalViewSet(viewsets.ModelViewSet):
    queryset = Proposal.objects.all()
    serializer_class = ProposalSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        proposal = serializer.save(researcher=self.request.user)
        # Notify Head of Division
        hods = User.objects.filter(role="headOfDivision")
        for hod in hods:
            Notification.objects.create(
                user=hod,
                title=f"New Proposal Submitted: {proposal.title}",
                type="Info",
                comment="Please review this proposal.",
            )

    @action(detail=True, methods=["post"])
    def upload_final(self, request, pk=None):
        proposal = self.get_object()
        file = request.FILES.get("file")
        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)
        proposal.final_report = file
        proposal.status = "Final Submitted"
        proposal.save()
        # Notify Head of Division
        hods = User.objects.filter(role="headOfDivision")
        for hod in hods:
            Notification.objects.create(
                user=hod,
                title=f"Final Report Submitted: {proposal.title}",
                type="Info",
                comment="Please review final report.",
            )
        return Response(ProposalSerializer(proposal).data)

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        proposal = self.get_object()
        user = request.user

        if user.role == "headOfDivision" and proposal.status == "Pending HOD":
            proposal.status = "Pending HoDept"
            proposal.save()
            # Notify Head of Department
            hodpt = User.objects.filter(role="headOfDepartment")
            for hod in hodpt:
                Notification.objects.create(
                    user=hod,
                    title=f"Proposal Pending Approval: {proposal.title}",
                    type="Info",
                    comment="Please review proposal.",
                )
        elif user.role == "headOfDepartment" and proposal.status == "Pending HoDept":
            proposal.status = "Approved"
            proposal.save()
            # Notify Researcher
            Notification.objects.create(
                user=proposal.researcher,
                title=f"Proposal Approved: {proposal.title}",
                type="Info",
                comment="You can now submit final report if needed.",
            )
        elif user.role == "headOfDivision" and proposal.status == "Final Submitted":
            proposal.status = "Cleared"
            proposal.save()
            # Notify Researcher
            Notification.objects.create(
                user=proposal.researcher,
                title=f"Final Report Cleared: {proposal.title}",
                type="Info",
                comment="Your final report has been cleared.",
            )
        return Response(ProposalSerializer(proposal).data)


    @action(detail=False, methods=['get'])
    def available(self, request):
        """List proposals with no researcher assigned yet"""
        proposals = Proposal.objects.filter(researcher__isnull=True)
        serializer = self.get_serializer(proposals, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def my_researches(self, request):
        """List proposals submitted by logged-in user"""
        proposals = Proposal.objects.filter(researcher=request.user)
        serializer = self.get_serializer(proposals, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def submit_available(self, request, pk=None):
        """Assign logged-in researcher to a proposal"""
        proposal = self.get_object()
        if proposal.researcher:
            return Response({"error": "Already submitted"}, status=400)
        proposal.researcher = request.user
        proposal.status = "In Progress"
        proposal.save()
        return Response(self.get_serializer(proposal).data)



