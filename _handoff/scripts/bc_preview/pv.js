<script id="xh-bc-preview">(function(){
/* Xem trước bằng chứng (popup). Tệp thật do người dùng tải lên được giữ trong IndexedDB theo id bằng chứng;
   bằng chứng mẫu (không có tệp thật) được dựng thành PDF minh hoạ để xem trước. */
var DB='xhBcFiles',ST='f',pend=null;
function db(){return new Promise(function(ok,no){try{var r=indexedDB.open(DB,1);r.onupgradeneeded=function(){r.result.createObjectStore(ST)};r.onsuccess=function(){ok(r.result)};r.onerror=function(){no(r.error)}}catch(e){no(e)}})}
function put(id,v){return db().then(function(d){return new Promise(function(ok){var t=d.transaction(ST,'readwrite');t.objectStore(ST).put(v,id);t.oncomplete=function(){ok()};t.onerror=function(){ok()}})}).catch(function(){})}
function get(id){return db().then(function(d){return new Promise(function(ok){var q=d.transaction(ST).objectStore(ST).get(id);q.onsuccess=function(){ok(q.result||null)};q.onerror=function(){ok(null)}})}).catch(function(){return null})}
window.xhBcFile={pend:function(f){pend=f||null},save:function(id){if(!pend||!id)return;var f=pend;pend=null;return put(id,{blob:f,name:f.name,type:f.type||''})},get:get};

function ext(n){var m=String(n||'').toLowerCase().match(/\.([a-z0-9]+)(?:\s|\(|$)/);return m?m[1]:''}
window.xhBcExt=ext;
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(t){if(!t)return'';var d=new Date(t);if(isNaN(d))return String(t);function p(x){return(x<10?'0':'')+x}return p(d.getDate())+'/'+p(d.getMonth()+1)+'/'+d.getFullYear()+' '+p(d.getHours())+':'+p(d.getMinutes())}

/* Ngắt dòng theo độ rộng */
function wrap(c,txt,w){var out=[];String(txt||'').split('\n').forEach(function(par){var ws=par.split(' '),l='';ws.forEach(function(x){var t=l?l+' '+x:x;if(c.measureText(t).width>w&&l){out.push(l);l=x}else l=t});out.push(l)});return out}

/* Dựng 1 trang A4 bằng canvas -> JPEG -> PDF (hỗ trợ đủ dấu tiếng Việt) */
function mockPdf(b,m){
  var W=1240,H=1754,cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
  var F='"Inter","Segoe UI",Arial,sans-serif',L=110,R=W-110;
  c.fillStyle='#fff';c.fillRect(0,0,W,H);c.fillStyle='#111827';c.textBaseline='alphabetic';
  // quốc hiệu
  c.textAlign='center';
  c.font='600 22px '+F;wrap(c,(m.donVi||'BỘ, NGÀNH / ĐỊA PHƯƠNG').toUpperCase(),420).forEach(function(s,i){c.fillText(s,L+210,150+i*30)});
  c.fillRect(L+150,150+30*Math.max(1,wrap(c,(m.donVi||'BỘ, NGÀNH / ĐỊA PHƯƠNG').toUpperCase(),420).length)-12,120,1.5);
  c.font='700 22px '+F;c.fillText('CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM',R-250,150);
  c.font='600 22px '+F;c.fillText('Độc lập - Tự do - Hạnh phúc',R-250,180);c.fillRect(R-380,192,260,1.5);
  c.font='italic 20px '+F;c.fillText('Hà Nội, ngày '+fmt(b.luc).slice(0,10).replace(/\//g,' / '),R-250,232);
  // tiêu đề
  c.font='700 34px '+F;c.fillText('TÀI LIỆU BẰNG CHỨNG',W/2,330);
  c.font='500 22px '+F;c.fillStyle='#374151';wrap(c,m.tieuChi||'',W-300).forEach(function(s,i){c.fillText(s,W/2,372+i*30)});
  // bảng thông tin
  c.textAlign='left';var y=470,rows=[['Tên tệp',b.ten],['Đối tượng đánh giá',m.doiTuong||''],['Tài liệu cần cung cấp',m.loai||b.loai||''],['Người tải lên',b.nguoiTai||''],['Thời gian tải lên',fmt(b.luc)],['Ghi chú',b.ghiChu||'—']];
  c.strokeStyle='#d1d5db';c.lineWidth=1.5;
  rows.forEach(function(r){c.font='400 22px '+F;var ls=wrap(c,r[1],R-L-300),h=Math.max(1,ls.length)*30+26;
    c.fillStyle='#f3f4f6';c.fillRect(L,y,280,h);c.strokeRect(L,y,R-L,h);c.beginPath();c.moveTo(L+280,y);c.lineTo(L+280,y+h);c.stroke();
    c.fillStyle='#111827';c.font='600 22px '+F;c.fillText(r[0],L+16,y+36);c.font='400 22px '+F;ls.forEach(function(s,i){c.fillText(s,L+300,y+36+i*30)});y+=h});
  // nội dung tóm tắt
  y+=60;c.font='700 24px '+F;c.fillText('I. Nội dung tóm tắt',L,y);y+=40;c.font='400 22px '+F;
  var nd='Tài liệu do đơn vị cung cấp để chứng minh kết quả tự đánh giá đối với '+(m.ma||'tiêu chí')+'. Nội dung bao gồm văn bản, số liệu và minh chứng triển khai thực tế tại đơn vị trong kỳ đánh giá; các số liệu được tổng hợp từ hệ thống quản lý và đã được lãnh đạo đơn vị phê duyệt trước khi gửi Trung tâm Dữ liệu quốc gia.';
  wrap(c,nd,R-L).forEach(function(s){c.fillText(s,L,y);y+=32});
  y+=30;c.font='700 24px '+F;c.fillText('II. Danh mục tài liệu kèm theo',L,y);y+=40;c.font='400 22px '+F;
  ['1. Văn bản ban hành / quyết định liên quan (bản ký số).','2. Bảng tổng hợp số liệu theo kỳ đánh giá.','3. Ảnh chụp màn hình hệ thống, nhật ký vận hành (nếu có).'].forEach(function(s){c.fillText(s,L+20,y);y+=34});
  var e=ext(b.ten);if(e&&e!=='pdf'){y+=26;c.fillStyle='#92400e';c.font='italic 20px '+F;wrap(c,'Tệp gốc định dạng .'+e+' — hệ thống chuyển sang PDF để xem trước. Bấm "Tải xuống" để lấy tệp gốc.',R-L).forEach(function(s){c.fillText(s,L,y);y+=28});c.fillStyle='#111827'}
  // ký
  c.textAlign='center';c.font='700 22px '+F;c.fillText('THỦ TRƯỞNG ĐƠN VỊ',R-220,Math.max(y+90,1420));c.font='italic 20px '+F;c.fillText('(Đã ký số)',R-220,Math.max(y+90,1420)+32);
  // dấu mờ
  c.save();c.translate(W/2,H/2);c.rotate(-Math.PI/6);c.font='700 76px '+F;c.fillStyle='rgba(193,8,0,0.07)';c.fillText('DỮ LIỆU MẪU – XEM TRƯỚC',0,0);c.restore();
  c.font='400 18px '+F;c.fillStyle='#6b7280';c.fillText('Trang 1/1',W/2,H-60);
  var jpg=atob(cv.toDataURL('image/jpeg',0.9).split(',')[1]);
  return buildPdf(jpg,W,H,b.ten);
}
function pdfStr(t){var o='\xFE\xFF';for(var i=0;i<t.length;i++){var c=t.charCodeAt(i);o+=String.fromCharCode(c>>8,c&255)}return '('+o.replace(/[\\()]/g,'\\$&')+')'}
function buildPdf(jpg,w,h,title){
  var PW=595.28,PH=841.89,parts=[],off=[],len=0;
  function add(s){parts.push(s);len+=s.length}
  function obj(n,body){off[n]=len;add(n+' 0 obj\n'+body+'\nendobj\n')}
  add('%PDF-1.4\n%\xE2\xE3\xCF\xD3\n');
  obj(1,'<< /Type /Catalog /Pages 2 0 R >>');
  obj(2,'<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
  obj(3,'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 '+PW+' '+PH+'] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>');
  obj(4,'<< /Type /XObject /Subtype /Image /Width '+w+' /Height '+h+' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length '+jpg.length+' >>\nstream\n'+jpg+'\nendstream');
  var cs='q '+PW+' 0 0 '+PH+' 0 0 cm /Im0 Do Q';obj(5,'<< /Length '+cs.length+' >>\nstream\n'+cs+'\nendstream');
  obj(6,'<< /Title '+pdfStr(title||'Bằng chứng')+' /Producer (XHCSDL) >>');
  var x=len,t='xref\n0 7\n0000000000 65535 f \n';for(var i=1;i<=6;i++)t+=('000000000'+off[i]).slice(-10)+' 00000 n \n';
  add(t+'trailer\n<< /Size 7 /Root 1 0 R /Info 6 0 R >>\nstartxref\n'+x+'\n%%EOF');
  var s=parts.join(''),u=new Uint8Array(s.length);for(var k=0;k<s.length;k++)u[k]=s.charCodeAt(k)&255;
  return new Blob([u],{type:'application/pdf'});
}

var ICO={x:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
dl:'<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/></svg>',
ex:'<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>',
f:'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/></svg>'};

var cur=null;
function close(){if(!cur)return;var o=cur.ov;document.removeEventListener('keydown',cur.key,true);cur.el.remove();cur.urls.forEach(function(u){URL.revokeObjectURL(u)});cur=null;document.body.style.overflow=o||''}
window.xhBcPv=function(b,m){
  if(!b)return;m=m||{};close();
  var el=document.createElement('div');el.className='xh-pv';el.setAttribute('role','dialog');el.setAttribute('aria-modal','true');el.setAttribute('aria-label','Xem trước bằng chứng '+b.ten);
  var meta=[m.ma,b.nguoiTai,fmt(b.luc)].filter(Boolean).map(esc).join(' · ');
  el.innerHTML='<div class="xh-pv-bg"></div><div class="xh-pv-box"><div class="xh-pv-hd"><span class="xh-pv-ic">'+ICO.f+'</span><div class="xh-pv-tt"><div class="xh-pv-nm" title="'+esc(b.ten)+'">'+esc(b.ten)+'</div><div class="xh-pv-mt">'+meta+'</div></div><div class="xh-pv-ac"><button type="button" class="xh-pv-b" data-a="tab">'+ICO.ex+'<span>Mở tab mới</span></button><button type="button" class="xh-pv-b" data-a="dl">'+ICO.dl+'<span>Tải xuống</span></button><button type="button" class="xh-pv-x" data-a="x" aria-label="Đóng">'+ICO.x+'</button></div></div>'+(m.loai?'<div class="xh-pv-req"><b>Tài liệu cần cung cấp:</b> '+esc(m.loai)+'</div>':'')+'<div class="xh-pv-bd"><div class="xh-pv-ld">Đang tải bản xem trước…</div></div></div>';
  var ov=document.body.style.overflow;document.body.appendChild(el);document.body.style.overflow='hidden';
  cur={el:el,urls:[],ov:ov,key:function(e){if(e.key==='Escape'){e.stopPropagation();close()}}};var me=cur;
  document.addEventListener('keydown',cur.key,true);
  var bd=el.querySelector('.xh-pv-bd'),src=null,dlBlob=null,dlName=b.ten;
  el.addEventListener('click',function(e){var a=e.target.closest('[data-a]');if(e.target.classList.contains('xh-pv-bg')){close();return}if(!a)return;var k=a.getAttribute('data-a');
    if(k==='x')close();else if(k==='tab'&&src)window.open(src,'_blank');
    else if(k==='dl'&&(dlBlob||src)){var l=document.createElement('a');l.href=dlBlob?url(dlBlob):src;l.download=dlName;document.body.appendChild(l);l.click();l.remove()}});
  function url(bl){var u=URL.createObjectURL(bl);me.urls.push(u);return u}
  setTimeout(function(){var x=el.querySelector('.xh-pv-x');x&&x.focus()},0);
  if(b.kieu==='duong-dan'&&b.duongDan){src=b.duongDan;el.querySelector('[data-a="dl"]').style.display='none';
    bd.innerHTML='<div class="xh-pv-em">'+ICO.ex+'<div>Bằng chứng dạng đường dẫn</div><a href="'+esc(b.duongDan)+'" target="_blank" rel="noopener">'+esc(b.duongDan)+'</a></div>';return}
  get(b.id).then(function(f){if(me!==cur)return;
    var e=ext(f?f.name:b.ten);
    if(f&&(e==='pdf'||/pdf/.test(f.type))){src=url(f.blob);dlBlob=f.blob;bd.innerHTML='<iframe class="xh-pv-fr" title="'+esc(b.ten)+'" src="'+src+'#view=FitH&navpanes=0"></iframe>';return}
    if(f&&/^image\//.test(f.type)){src=url(f.blob);dlBlob=f.blob;bd.innerHTML='<div class="xh-pv-img"><img alt="'+esc(b.ten)+'" src="'+src+'"></div>';return}
    var pdf;try{pdf=mockPdf(b,m)}catch(err){bd.innerHTML='<div class="xh-pv-em">Không dựng được bản xem trước.</div>';return}
    src=url(pdf);dlBlob=f?f.blob:pdf;if(!f&&e!=='pdf')dlName=String(b.ten).replace(/\.[a-z0-9]+$/i,'')+'.pdf';
    bd.innerHTML='<iframe class="xh-pv-fr" title="'+esc(b.ten)+'" src="'+src+'#view=FitH&navpanes=0"></iframe>';
  });
};
})();</script>
