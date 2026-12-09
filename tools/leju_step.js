const S=JSON.parse(localStorage._st||'null');const M=JSON.parse(localStorage._map);const D=JSON.parse(localStorage._rows||'{}');
const ymv=s=>{const [y,m]=s.split('/').map(Number);return y*12+m};const C2=ymv('113/12'),C5=ymv('110/12');
const url=(n,pg)=>{const v=M[n];return 'https://www.leju.com.tw/price_list/'+encodeURIComponent(v.area[0]==='F'?'新北市':'桃園市')+'?area='+v.area+'&oid='+v.oid+'&bType=0'+(pg>1?'&pg='+pg:'')};
let msg='';
if(S&&S.cur){const [n,pg]=S.cur;let rows=[];for(let i=0;i<35;i++){rows=[...document.querySelectorAll('tr')].map(tr=>{const td=[...tr.querySelectorAll('td')];if(td.length<9)return null;const tx=td.map(t=>t.innerText.replace(/\s+/g,' ').trim());return /^\d{3}\/\d{2}/.test(tx[0])?tx.slice(0,11):null}).filter(Boolean);if(rows.length)break;await new Promise(r=>setTimeout(r,300))}
 const ok=location.href.includes(M[n].oid)&&(pg===1||location.href.includes('pg='+pg));
 S.r=S.r||{};if(ok&&!rows.length&&!S.r[n+pg]){S.r[n+pg]=1;msg='RETRY '+n+' '+pg;S.q.unshift([n,pg])}else if(!ok){msg='WRONGPAGE '+n+' '+pg;S.q.unshift([n,pg])}else{
 D[n]=(D[n]||[]).concat(rows.map(r=>r.join('|')));
 const last=rows.length?ymv(rows[rows.length-1][0]):0;const in2=D[n].filter(r=>ymv(r.split('|')[0])>=C2&&!r.includes('特殊交易')).length;
 if(rows.length===20&&(last>=C2||(in2===0&&last>=C5)))S.q.unshift([n,pg+1]);
 msg=n+' p'+pg+' +'+rows.length+' last '+(rows.length?rows[rows.length-1][0]:'-')+' in2y '+in2;}
 localStorage._rows=JSON.stringify(D)}
const st=S||{q:Object.keys(M).map(n=>[n,1])};st.cur=st.q.shift()||null;localStorage._st=JSON.stringify(st);
if(st.cur){location.href=url(st.cur[0],st.cur[1])}
msg+' | next '+(st.cur?st.cur.join(' p'):'DONE')+' | left '+st.q.length
