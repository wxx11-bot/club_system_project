from django.shortcuts import render
from django.http import JsonResponse
from .models import User


def user_login(request):
    """用户登录视图"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        print(f"🔍 调试 - 收到登录请求: 用户名='{username}', 密码='{password}'")  # 调试信息

        try:
            user = User.objects.get(username=username)
            print(f"🔍 调试 - 找到用户: {user.username}, 数据库密码: {user.password}")  # 调试信息

            # 直接比较密码
            if user.password == password:
                print("🔍 调试 - 密码匹配成功")  # 调试信息
                request.session['user_id'] = user.id
                request.session['user_role'] = user.role
                print(f"🔍 调试 - 设置session: user_id={user.id}, role={user.role}")  # 调试信息

                return JsonResponse({
                    'success': True,
                    'message': '登录成功',
                    'role': user.role
                })
            else:
                print(f"🔍 调试 - 密码不匹配: 输入='{password}', 数据库='{user.password}'")  # 调试信息
                return JsonResponse({
                    'success': False,
                    'message': '密码错误'
                })

        except User.DoesNotExist:
            print(f"🔍 调试 - 用户不存在: {username}")  # 调试信息
            return JsonResponse({
                'success': False,
                'message': '用户不存在'
            })

    return render(request, 'users/login.html')