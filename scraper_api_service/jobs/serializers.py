from rest_framework import serializers
from .models import Job, Skill

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ('id','name',)



class JobSerializer(serializers.ModelSerializer):
    skills = serializers.SerializerMethodField( read_only=True)
    class Meta:
        model = Job
        fields = ['id','title','company','salary','skills','url','posted_at','scraped_at']

    def get_skills(self, obj):
        return [skill.name for skill in obj.skills.all()]
