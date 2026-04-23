from django.shortcuts import render

# Create your views here.
from app.models import *
from django.db.models import *
from django.db.models.functions import Length
def EmpToDeptJoin(request):
    QLSEDO=Emp.objects.select_related('deptno').all()
    QLSEDO=Emp.objects.select_related('deptno').filter(comm__isnull=False)
    QLSEDO=Emp.objects.select_related('deptno').filter(deptno__dname='accounting')
    
    ms=Emp.objects.aggregate(Max('sal'))
    print(ms)

    ms=Emp.objects.aggregate(maxs=Max('sal'))
    print(ms)
    print(ms['maxs'])

    MSED=Emp.objects.values('deptno').annotate(Max('sal'))
    print(MSED)

    MSED=Emp.objects.values('deptno').annotate(Max('sal')).filter(deptno=10)
    print(MSED)

    AAOP=Emp.objects.aggregate(Max('sal'),Avg('sal'),Min('sal'),Count('sal'))
    print(AAOP)

    AAOP=Emp.objects.aggregate(mxs=Max('sal'),avs=Avg('sal'),mis=Min('sal'),cs=Count('sal'))
    print(AAOP)

    QLSEDO=Emp.objects.select_related('deptno').all()
    QLSEDO=Emp.objects.select_related('deptno').annotate(LE=Length('ename')).filter(LE=5).all()
    
    MSED=Emp.objects.values('deptno').annotate(mxs=Max('sal'))
    print(MSED)

    MSED=Emp.objects.values('deptno').annotate(mxs=Max('sal')).filter(mxs__gt=2000)
    print(MSED)

    davgsal=Emp.objects.filter(deptno=10).aggregate(Avg('sal'))
    Avgsal=davgsal['sal__avg']
    Emp.objects.filter(sal__gt=Avgsal)

    QLSEDO=Emp.objects.select_related('mgr').filter(sal__gt=200000)
    print(QLSEDO)

    QLSEDO=Emp.objects.select_related('mgr').filter(mgr__sal__gt=20000)
    print(QLSEDO)
    
    QLSEDO=Emp.objects.select_related('mgr').filter(sal__gt=F('mgr__sal'))
    print(QLSEDO)

    QLSEDO=Emp.objects.select_related('mgr').filter(comm__isnull=False,comm__gt=F('sal'))
    print(QLSEDO)

    # DISPLAY NAME OF THE EMPLOYEES EARNING MORE THAN MONIKA
    QLSEDO=Emp.objects.values('ename').annotate
    print(QLSEDO)
    d={'QLSEDO':QLSEDO}
    return render(request,'EmpToDeptJoin.html',d)



def EmpToMgrJoin(request):
    QLSEMO=Emp.objects.select_related('mgr').all()
    QLSEMO=Emp.objects.select_related('mgr').filter(sal__gt=30000)
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__sal__gte=20000)
    QLSEMO=Emp.objects.select_related('mgr').filter(ename='monika')
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__ename='monika')
    QLSEMO=Emp.objects.select_related('mgr').filter(job='python developer')
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__job='python developer')
    QLSEMO=Emp.objects.select_related('mgr').filter(empno=3456)
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__empno=2345)
    QLSEMO=Emp.objects.select_related('mgr').filter(deptno=20)
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__deptno=20)
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr=2345)
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__mgr=1234)
    QLSEMO=Emp.objects.select_related('mgr').filter(hiredate='2026-01-26')
    QLSEMO=Emp.objects.select_related('mgr').filter(mgr__hiredate='2026-01-26')
    QLSEMO=Emp.objects.select_related('mgr').filter(comm__isnull=True)
    d={'QLSEMO':QLSEMO}
    return render(request,'EmpToMgrJoin.html',d)




def EmpToDeptToMgrJoin(request):
    QLSEDMO=Emp.objects.select_related('deptno','mgr').all()
    QLSEDMO=Emp.objects.select_related('deptno','mgr').filter(deptno__dloc='bangalore')
    d={'QLSEDMO':QLSEDMO}
    return render(request,'EmpToDeptToMgrJoin.html',d)




def DeptToEmpPrefetch(request):
    QSLDEO=Dept.objects.prefetch_related('emp_set').all()
    QSLDEO=Dept.objects.prefetch_related('emp_set').filter(dname__in=('accounting','testing'))
    QSLDEO=Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(sal__gt=200000)))
    

    d={'QSLDEO':QSLDEO}
    return render(request,'DeptToEmpPrefetch.html',d)