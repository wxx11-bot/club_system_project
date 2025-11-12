from django.shortcuts import render
from django.http import JsonResponse
from .models import Club


def club_list(request):
    """获取社团列表"""
    clubs = Club.objects.filter(status='approved')
    data = []
    for club in clubs:
        data.append({
            'id': club.id,
            'name': club.name,
            'description': club.description,
            'leader': club.leader.name if club.leader.name else club.leader.username
        })

    return JsonResponse(data, safe=False)


def create_club(request):
    """创建社团"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')

        # 这里简化了，实际应该从session获取当前用户
        club = Club.objects.create(
            name=name,
            description=description,
            leader_id=1,  # 临时使用第一个用户作为负责人
            status='pending'
        )

        return JsonResponse({
            'success': True,
            'message': '社团申请提交成功，等待审核'
        })

    return render(request, 'clubs/create_club.html')