# from django.db import models

# class AttackLog(models.Model):
#     attack_type = models.CharField(max_length=100)
#     attacker_ip = models.CharField(max_length=50)
#     timestamp = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.attack_type} - {self.attacker_ip}"

from django.db import models

class AttackLog(models.Model):
    attack_type = models.CharField(max_length=100)
    attacker_ip = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)
    severity = models.CharField(max_length=20, default="LOW")
    is_blocked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.attack_type} - {self.attacker_ip}"
