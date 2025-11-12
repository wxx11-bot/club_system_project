from django.db import models
from clubs.models import Club
from users.models import User

class Activity(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, verbose_name='所属社团')
    name = models.CharField(max_length=100, verbose_name='活动名称')
    description = models.TextField(blank=True, verbose_name='活动描述')
    activity_time = models.DateTimeField(verbose_name='活动时间')
    location = models.CharField(max_length=100, verbose_name='活动地点')
    deadline = models.DateTimeField(verbose_name='报名截止时间')
    created_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'activity'  # 指定使用我们手动创建的表名
        verbose_name = '活动'
        verbose_name_plural = '活动管理'

    def __str__(self):
        return self.name

class ActivitySign(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, verbose_name='活动')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    sign_time = models.DateTimeField(auto_now_add=True, verbose_name='报名时间')
    attended = models.BooleanField(default=False, verbose_name='是否参加')

    class Meta:
        db_table = 'activity_sign'  # 指定使用我们手动创建的表名
        verbose_name = '活动报名'
        verbose_name_plural = '活动报名管理'

    def __str__(self):
        return f"{self.user.username} - {self.activity.name}"