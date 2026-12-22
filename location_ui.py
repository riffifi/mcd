from pathlib import Path
import re
root=Path('.ui/referral/smali')
consumer='Ljava/util/function/Consumer;'
bridge='Lru/local/mcd/PlatformFix;'
for name in ['ix9','fx9']:
    p=root/(name+'.smali')
    s=p.read_text()
    if '.implements '+consumer in s:
        continue
    assert ('LocationLiveData.kt' in s if name=='ix9' else 'Lmq6;->invoke' in s)
    s=re.sub(r'(^\.source [^\n]+)',r'\1\n.implements '+consumer,s,count=1,flags=re.M)
    dispatch='Landroidx/lifecycle/LiveData;->postValue' if name=='ix9' else 'Lfx9;->onSuccess'
    s+='\n.method public final accept(Ljava/lang/Object;)V\n    .locals 0\n    invoke-virtual {p0, p1}, '+dispatch+'(Ljava/lang/Object;)V\n    return-void\n.end method\n'
    if name=='ix9':
        def inject(method,needle,code):
            global s
            a=s.index('.method public final '+method)
            b=s.index('.end method',a)
            i=s.index(needle,a,b)
            s=s[:i]+code+s[i:]
        before='a(Lmq6;)V\n    .locals 2'
        assert s.count(before)==1
        s=s.replace(before,'a(Lmq6;)V\n    .locals 3')
        inject('a(Lmq6;)', '    iget-object v0, p0, Lix9;->c:',f'''    new-instance v0, Lfx9;
    invoke-direct {{v0, p1}}, Lfx9;-><init>(Lmq6;)V
    iget-object v1, p0, Lix9;->a:Landroid/content/Context;
    const/4 v2, 0x1
    invoke-static {{v1, v0, v2}}, {bridge}->start(Landroid/content/Context;{consumer}Z)Z
    move-result v2
    if-eqz v2, :platform_unavailable
    return-void
    :platform_unavailable
''')
        inject('b()V','    iget-object v0, p0, Lix9;->c:',f'    invoke-static {{p0}}, {bridge}->stop({consumer})V\n')
        inject('b()V','    const-wide/16 v2, 0x3e8',f'''    invoke-virtual {{p0}}, Landroidx/lifecycle/LiveData;->hasActiveObservers()Z
    move-result v2
    if-eqz v2, :inactive
    iget-object v2, p0, Lix9;->a:Landroid/content/Context;
    const/4 v3, 0x0
    invoke-static {{v2, p0, v3}}, {bridge}->start(Landroid/content/Context;{consumer}Z)Z
    move-result v2
    if-eqz v2, :huawei
    :inactive
    return-void
    :huawei
''')
        inject('onInactive()V','    iget-object v0, p0, Lix9;->c:',f'    invoke-static {{p0}}, {bridge}->stop({consumer})V\n')
    p.write_text(s)
