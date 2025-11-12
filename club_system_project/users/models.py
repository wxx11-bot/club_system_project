from django.db import models


class User(models.Model):
    # 角色选择
    ROLE_CHOICES = [
        ('admin', '管理员'),
        ('leader', '社团负责人'),
        ('member', '普通成员'),
    ]

    # 字段定义
    username = models.CharField(max_length=50, unique=True, verbose_name='用户名')
    password = models.CharField(max_length=100, verbose_name='密码')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='member', verbose_name='角色')
    name = models.CharField(max_length=50, blank=True, verbose_name='姓名')
    student_id = models.CharField(max_length=20, blank=True, verbose_name='学号')
    created_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'user'  # 指定使用我们手动创建的表名
        verbose_name = '用户'
        verbose_name_plural = '用户管理'

    def __str__(self):
        return self.username