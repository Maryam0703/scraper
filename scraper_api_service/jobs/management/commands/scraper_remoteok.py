from django.core.management.base import BaseCommand
from jobs.models import Skill, Job
from jobs.services.scraper import fetch_remoteok_jobs


class Command (BaseCommand):

    def handle(self, *args, **options):
        jobs = fetch_remoteok_jobs()

        for job_data in jobs :
            job, created = Job.objects.update_or_create(
                url=job_data['url'],
                defaults={
                    'title': job_data['title'],
                    'company': job_data['company'],
                    'location': job_data['location'],
                    'salary': job_data['salary'],
                    'posted_at': job_data['posted_at'],
                }
            )

            job.skills.clear()
            for skill_name in job_data["skills"]:
                skill, _ = Skill.objects.get_or_create(name=skill_name)
                job.skills.add(skill)

            job.save()

        self.stdout.write(self.style.SUCCESS("Jobs saved to database"))

