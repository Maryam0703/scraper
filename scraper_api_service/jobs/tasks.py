from celery import shared_task
from jobs.services.scraper import fetch_remoteok_jobs
from jobs.models import Job, Skill

@shared_task
def scare_remoteok_jobs():
    jobs = fetch_remoteok_jobs()


    for job in jobs:
        job, created = Job.objects.get_or_create(
            url=job['url'],
            defaults={
                'title': job['title'],
                'location': job['location'],
                'salary': job['salary'],
                'posted_at': job['posted_at'],

            }
        )
        skills= job.get('skills', [])
        if skills:
            skills_objs=[]
            for skill in skills:
                skill_obj, _ = Skill.objects.get_or_create(nme=skill)
                skills_objs.append(skill_obj)
            job.skills.set(skills_objs)
