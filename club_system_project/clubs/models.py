from django.db import models
from users.models import User  # 导入User模型


class Club(models.Model):
    # 状态选择
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已通过'),
    ]

    name = models.CharField(max_length=100, verbose_name='社团名称')
    description = models.TextField(blank=True, verbose_name='社团描述')
    leader = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='负责人')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    created_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'club'  # 指定使用我们手动创建的表名
        verbose_name = '社团'
        verbose_name_plural = '社团管理'

    def __str__(self):
        return self.name


class Member(models.Model):
    # 状态选择
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已通过'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    club = models.ForeignKey(Club, on_delete=models.CASCADE, verbose_name='社团')
    join_time = models.DateTimeField(auto_now_add=True, verbose_name='加入时间')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name='状态')

    class Meta:
        db_table = 'member'  # 指定使用我们手动创建的表名
        verbose_name = '成员'
        verbose_name_plural = '成员管理'

    def __str__(self):
        return f"{self.user.username} - {self.club.name}"