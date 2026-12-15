/* ===== DỮ LIỆU DEMO (Bộ Tài chính, mỗi bước 1 kỳ) — cập nhật __STAMP__ (giờ VN) =====
   Mọi bản ghi demo có trường "_demo" và mã chứa "DEMO". Xoá sau buổi demo: xoá nguyên khối <script id="xh-demo-seed"> này
   và thay bằng khối dọn dữ liệu (xem _handoff/DEMO.md); trình duyệt tự gỡ bản ghi demo đã lưu. */
(function(){var V='__STAMP__',D=__DATA__,X=__LSX__,P='poc:xhcsdl:data:';
function merge(ent,arr){if(!D[ent]||!Array.isArray(arr))return arr;var ids={};D[ent].forEach(function(r){ids[r.id]=1});return D[ent].concat(arr.filter(function(e){return !(e&&(e._demo||ids[e.id]))}))}
window.xhDemo=merge;window.xhDemoSkip=function(p){return /-DEMO-/.test(p.kyId||'')&&p.kyId!=='K-MTT-DEMO-16'};window.xhDemoStamp=V;
try{if(localStorage.getItem('xhDemo_v')!==V){Object.keys(D).forEach(function(ent){var raw=localStorage.getItem(P+ent);if(raw==null)return;try{var v=JSON.parse(raw);if(Array.isArray(v))localStorage.setItem(P+ent,JSON.stringify(merge(ent,v)))}catch(e){}});
Object.keys(X).forEach(function(k){try{var cur=JSON.parse(localStorage.getItem(k)||'null');var add=X[k];if(Array.isArray(add)){var ids={};add.forEach(function(r){ids[r.id]=1});cur=add.concat((Array.isArray(cur)?cur:[]).filter(function(e){return !(e&&(e._demo||ids[e.id]))}))}else{cur=Object.assign({},cur&&typeof cur==='object'?cur:{});Object.keys(cur).forEach(function(q){if(cur[q]&&cur[q]._demo)delete cur[q]});Object.assign(cur,add)}localStorage.setItem(k,JSON.stringify(cur))}catch(e){}});
localStorage.setItem('xhDemo_v',V)}}catch(e){}})();
