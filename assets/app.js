const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)],Q=new URLSearchParams(location.search);
const get=(k,d)=>{try{return JSON.parse(localStorage[k])??d}catch{return d}},set=(k,v)=>{try{localStorage[k]=JSON.stringify(v)}catch{}};
addEventListener('scroll',()=>$('.top').classList.toggle('up',scrollY>8),{passive:true});
$('.burger').onclick=e=>e.currentTarget.setAttribute('aria-expanded',$('#nav').classList.toggle('open'));
if('IntersectionObserver' in window){document.documentElement.classList.add('js');const o=new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}}));$$('.reveal').forEach(x=>o.observe(x))}
const list=$('#list');
if(list){const f=[$('#fq'),$('#fc'),$('#fy'),$('#fs')];['q','cat','city','sort'].forEach((k,i)=>f[i].value=Q.get(k)||'');const all=$$('.biz',list);
const run=()=>{const[q,c,y,s]=f.map(x=>x.value);let n=0;(s?[...all].sort((a,b)=>b.dataset.rating-a.dataset.rating):all).forEach(x=>{const d=x.dataset;x.hidden=!((d.name+d.catname).toLowerCase().includes(q.toLowerCase())&&(!c||d.cat===c)&&(!y||d.city===y));n+=!x.hidden;list.append(x)});$('#count').textContent=n+(n===1?' business':' businesses');$('#empty').hidden=n>0};f.forEach(x=>x.oninput=run);run()}
const id=Q.get('id')||'real-estate-1',box=$('#biz');
function show(){const r=$('#reviews');if(!r)return;r.textContent='';const mine=get('reviews',[]).filter(x=>x.biz===id);
[...mine,{name:'Sample reviewer',stars:5,title:'Would visit again',text:'Friendly team and clear pricing.'},{name:'Sample reviewer',stars:4,title:'Good overall',text:'Small wait, but the service was worth it.'}].forEach(x=>{const d=document.createElement('article');d.className='card quote';[['p','★'.repeat(x.stars)+'☆'.repeat(5-x.stars)],['h3',x.title],['p',x.text],['small',x.name]].forEach(([t,v])=>{const e=document.createElement(t);e.textContent=v;d.append(e)});d.firstChild.style.color='#d99a00';r.append(d)})}
if(box){box.dataset.cat=id.startsWith('real-estate')?'real-estate':id.split('-')[0];const t=$(`template[data-id="${CSS.escape(id)}"]`)||$('template');box.append(t.content.cloneNode(true));document.title=$('h1',box).textContent+' | Review360';show()}
const rf=$('#rform');
if(rf){let v=0;const s=$$('.pick button',rf),paint=n=>s.forEach((b,i)=>{b.classList.toggle('lit',i<n);b.setAttribute('aria-checked',i+1===v)});
s.forEach((b,i)=>{b.onclick=()=>{v=i+1;paint(v)};b.onmouseenter=()=>paint(i+1);b.onmouseleave=()=>paint(v)});
rf.onsubmit=e=>{e.preventDefault();const m=$('.msg',rf),u=get('user'),d=Object.fromEntries(new FormData(rf));
if(!u){m.innerHTML='<a href="login.html"><u>Log in</u></a> first to post your review.';return}if(!v){m.textContent='Choose a star rating.';return}
set('reviews',[{...d,biz:d.biz||id,stars:v,name:u.name},...get('reviews',[])]);rf.reset();v=0;paint(0);m.textContent='Review posted. It is saved on this device.';show()}}
const a=$('#auth');
if(a){let code,mode='mobile';const signup=Q.get('mode')==='signup',i=a.elements.id,m=$('.msg',a),btn=$('button.btn',a),reset=()=>{code=null;$('#otpw').hidden=true;btn.textContent='Send code';m.textContent=''};
if(signup){$('#atitle').textContent='Create account';$('#nm').hidden=false;a.elements.name.required=true;$('#swap').textContent='Have an account? Log in';$('#swap').href='login.html'}
$$('.seg button',a).forEach(b=>b.onclick=()=>{mode=b.dataset.m;$$('.seg button',a).forEach(x=>x.classList.toggle('on',x===b));const e=mode==='email';i.type=e?'email':'tel';i.value='';i.placeholder=e?'you@example.com':'10-digit mobile number';$('#idl').textContent=e?'Email address':'Mobile number';reset()});
i.oninput=reset;
a.onsubmit=e=>{e.preventDefault();if(mode==='mobile'&&!/^[6-9]\d{9}$/.test(i.value)){m.textContent='Enter a valid 10-digit mobile number.';return}
if(!code){code=String(Math.floor(100000+Math.random()*900000));$('#otpw').hidden=false;btn.textContent='Verify code';m.textContent='Demo mode, no message is sent. Your code is '+code;return}
if(a.elements.otp.value!==code){m.textContent='That code does not match. Check it and try again.';return}
set('user',{name:a.elements.name.value||'Member',id:i.value});m.textContent='You are signed in.';setTimeout(()=>location.href='index.html',900)}}
$$('.lead').forEach(f=>f.onsubmit=e=>{e.preventDefault();const d=new FormData(f),n=$('.fab').href.split('?')[0];open(n+'?text='+encodeURIComponent(`${$('h3',f).textContent}\nName: ${d.get('name')}\nPhone: ${d.get('phone')}\n${d.get('message')}`),'_blank')});
