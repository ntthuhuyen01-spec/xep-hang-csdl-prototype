# Bằng chứng tự chấm chỉ nhận .pdf: dữ liệu mẫu đổi đuôi .pdf, upload chỉ .pdf, migrate localStorage cũ.
# Chạy 1 lần từ gốc repo (chạy lại sẽ lỗi assert).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','index.html')
s=open(P,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:80]); s=s.replace(old,new)
rep('HKt=[`pdf`,`docx`,`xlsx`,`png`]','HKt=[`pdf`]')
rep('HP=[`PDF`,`DOCX`,`XLSX`,`PNG`]','HP=[`PDF`]')
rep('(0,Z.jsx)(UC.Dragger,{accept:`.pdf,.docx,.xlsx,.png`,maxCount:1,beforeUpload:e=>{let t=U3(e,HP,20)',
    '(0,Z.jsx)(UC.Dragger,{accept:`.pdf`,maxCount:1,beforeUpload:e=>{let t=U3(e,HP,20)')
mig='''<script id="xh-mig-bc-pdf">(function(){try{var F='xhMig_bc_pdf_v1';if(localStorage.getItem(F))return;var P='poc:xhcsdl:data:',re=/(_minh_chung)\\.(docx|xlsx|png)"/g,ks=[];for(var i=0;i<localStorage.length;i++)ks.push(localStorage.key(i));ks.forEach(function(k){if(k.indexOf(P)!==0)return;var v=localStorage.getItem(k);if(v&&re.test(v)){re.lastIndex=0;localStorage.setItem(k,v.replace(re,'$1.pdf"'))}re.lastIndex=0});localStorage.setItem(F,'1')}catch(e){}})();</script>
'''
k=s.find('</title>')+len('</title>\n'); assert k>20
s=s[:k]+'    '+mig+s[k:]
open(P,'w',encoding='utf-8').write(s); print('ok')
