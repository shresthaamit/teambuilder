from django.db import models

class GroupSet(models.Model):
    section = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.section} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"

class Group(models.Model):
    group_set = models.ForeignKey(GroupSet, on_delete=models.CASCADE, related_name="groups")
    label = models.CharField(max_length=5)
    members = models.TextField()  

    def get_members_list(self):
        return self.members.split(",")
