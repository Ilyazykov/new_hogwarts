# the view buttons in named groups
import re as _re
GRP=[('Озеро','lake boat near hall green grot'),('Север','north'),('В замке','yard clo hut'),('Лужайка','lawn fly high broom'),('Квиддич','rink stad west dusk wall'),('Окрестности','pier'),('Вид сверху','map')]
a=s.index('<div class="set" id="views">');b=s.index('</div>',a)+6
bt={m[1]:m[0] for m in _re.finditer(r'<button data-v="(\w+)">[^<]*</button>',s[a:b])}
assert sorted(bt)==sorted(' '.join(g[1] for g in GRP).split())
s=s[:a]+'<div class="set" id="views"><div id="grp" role="tablist" aria-label="Места">'+''.join(f'<button role="tab" id="g{i}" aria-controls="p{i}" aria-selected="false" tabindex="-1">{n}</button>' for i,(n,v) in enumerate(GRP))+'</div>'+''.join(f'<div class="pl" role="tabpanel" id="p{i}" aria-labelledby="g{i}" hidden>'+''.join(bt[k] for k in v.split())+'</div>' for i,(n,v) in enumerate(GRP))+'</div>'+s[b:]
r("#views{flex-wrap:wrap;justify-content:center}#views button{min-height:40px;padding:0 6px}","#views{display:block;overflow:hidden;min-width:min(100%,560px)}#grp,.pl{display:flex;flex-wrap:wrap;justify-content:center}.pl[hidden]{display:none}#grp{border-bottom:1px solid var(--line)}#grp button{min-height:40px}#grp [aria-selected=true]{color:var(--gold);box-shadow:inset 0 -2px var(--gold)}@media(max-width:520px){#grp button,.pl button{padding:0 9px}}")
r("const frame=k=>{full(false);","const tabs=[...document.querySelectorAll('#grp button')],tab=i=>tabs.forEach((t,j)=>{t.setAttribute('aria-selected',i===j);t.tabIndex=i===j?0:-1;$('p'+j).hidden=i!==j});\ntabs.forEach((t,i)=>{t.onclick=()=>tab(i);t.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();const j=(i+d+tabs.length)%tabs.length;tab(j);tabs[j].focus()}}});tab(0);\nconst frame=k=>{document.querySelectorAll('[data-v]').forEach(b=>{const on=b.dataset.v===k;b.setAttribute('aria-pressed',on);if(on)tab(+b.parentNode.id.slice(1))});full(false);")

r("['lawn','lake','boat','near'].includes(k)","['lawn','lake','boat','near','broom'].includes(k)")
