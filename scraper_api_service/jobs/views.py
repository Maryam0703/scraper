from drf_spectacular.utils import extend_schema
from django_filters import FilterSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from .models import Job, Skill
from .serializers import JobSerializer, SkillSerializer


class JobsFilterSet(FilterSet):
    class Meta:
        model = Job
        fields = '__all__'

class SkillsFilterSet(FilterSet):
    class Meta:
        model = Skill
        fields = '__all__'

@extend_schema(tags=['Jobs'])
class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    filter_backends =[DjangoFilterBackend]
    filterset_class = JobsFilterSet

@extend_schema(tags=['Skills'])
class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = JobsFilterSet