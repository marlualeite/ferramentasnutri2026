import re, html, sys
import importlib.util as _u
_sp=_u.spec_from_file_location("spec",sys.argv[1]);SP=_u.module_from_spec(_sp);_sp.loader.exec_module(SP)
E=html.escape
import os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
src=open(BASE+'roda-da-saude/index.html',encoding='utf-8').read()
head=src[:src.index('<body')]
head=head.replace('<title>'+re.search(r'<title>(.*?)</title>',head).group(1)+'</title>','<title>'+SP.TITULO+'</title>')
head=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Questionário de pré-consulta '+SP.TITULO+', da nutricionista Lua Leite (CRN/DF 16507).">',head)
# remove css da roda
head=re.sub(r'\.rd-[^\n]*\n','',head)
logo=re.search(r'<img src="(data:image/png;base64,[^"]+)"',src).group(1)
envio=src[src.index('<section class="mr-envio'):src.index('</section>',src.index('<section class="mr-envio'))+10]
rodape=src[src.index('<footer class="mr-rodape">'):src.index('</footer>')+9]
scripts=src[src.index('</main>')+7:]
# tira o script específico da roda (o que define AREAS)
scripts=re.sub(r'<script>var AREAS=.*?</script>\n?','',scripts,flags=re.S)

S=SP.S
def campo(k,t,lab,req,o=None):
    o=o or {}; ast=' <span class="rx-req" aria-hidden="true">*</span>' if req else ''
    rq=' data-req="1"' if req else ''
    aj='<span class="mr-ajuda rx-ajuda">'+E(o["ajuda"])+'</span>' if o.get("ajuda") else ''
    if t in('t','d','a'):
        lab_h='<label class="mr-pergunta mr-p-sm" for="f-'+k+'">'+E(lab)+ast+'</label>'+aj
        if t=='a': inp='<textarea id="f-'+k+'" rows="3" data-k="'+k+'"></textarea>'
        else:
            typ='date' if t=='d' else ('email' if o.get('ac')=='email' else 'tel' if o.get('ac')=='tel' else 'text')
            inp='<input id="f-'+k+'" type="'+typ+'" data-k="'+k+'"'+(' autocomplete="'+o['ac']+'"' if o.get('ac') else '')+(' placeholder="'+E(o['ph'])+'"' if o.get('ph') else '')+'>'
        return '<div class="mr-campo"'+rq+' data-q="'+k+'">'+lab_h+inp+'</div>'
    if t in('r','m'):
        ops=''
        for i,op in enumerate(o['op']):
            if t=='r': ops+='<label><input type="radio" name="'+k+'" value="'+E(op)+'" data-k="'+k+'"><span>'+E(op)+'</span></label>'
            else: ops+='<label><input type="checkbox" data-k="'+k+'_'+str(i)+'" data-v="'+E(op)+'"><span>'+E(op)+'</span></label>'
        dica='<span class="mr-ajuda rx-ajuda">Pode marcar mais de uma.</span>' if t=='m' else ''
        return '<div class="mr-campo" role="group" aria-labelledby="l-'+k+'"'+rq+' data-q="'+k+'" data-tipo="'+t+'"><span class="mr-pergunta mr-p-sm" id="l-'+k+'">'+E(lab)+ast+'</span>'+aj+dica+'<div class="mr-chips">'+ops+'</div></div>'
    if t=='e':
        ops=''.join('<label><input type="radio" name="'+k+'" value="'+str(n)+'" data-k="'+k+'" aria-label="'+str(n)+'"><span>'+str(n)+'</span></label>' for n in range(o['de'],o['ate']+1))
        return '<div class="mr-campo"'+rq+' data-q="'+k+'" data-tipo="r"><span class="mr-pergunta mr-p-sm" id="l-'+k+'">'+E(lab)+ast+'</span><div class="mr-escala rx-esc" role="radiogroup" aria-labelledby="l-'+k+'">'+ops+'</div><div class="rx-ext"><span>'+str(o['de'])+' · '+E(o['min'])+'</span><span>'+str(o['ate'])+' · '+E(o['max'])+'</span></div></div>'
corpo=''
for i,(tit,intro,qs) in enumerate(S,1):
    corpo+='<div class="mr-secao"><span class="mr-num">'+str(i).zfill(2)+'</span><h2>'+E(tit)+'</h2></div>'
    if intro: corpo+='<p class="rx-intro">'+E(intro)+'</p>'
    for q in qs: corpo+=campo(*q)+'\n'
css='''<style>
.rx-req{color:var(--terra-texto);font-weight:700}
.rx-ajuda{display:block;font:14px/1.5 var(--font-body);color:var(--texto-meta);margin:2px 0 6px}
.rx-intro{font:15px/1.6 var(--font-body);color:var(--texto-corpo);margin:0 0 var(--space-4)}
.rx-esc{flex-wrap:wrap;margin-top:var(--space-2)}
.rx-ext{display:flex;justify-content:space-between;gap:var(--space-4);font:12px/1.4 var(--font-body);color:var(--texto-meta);margin-top:4px;max-width:520px}
.mr-campo.rx-falta{background:var(--terra-muted);border-radius:var(--radius-md);padding:var(--space-2) var(--space-4);margin-left:calc(-1*var(--space-4));margin-right:calc(-1*var(--space-4))}
.rx-progresso{position:sticky;top:0;z-index:3;height:4px;background:var(--linha)}.rx-progresso i{display:block;height:100%;width:0;background:var(--sage);transition:width .3s}
@media print{.rx-progresso,.rx-ok{display:none!important}}
.rx-ok{position:fixed;inset:0;z-index:9999;background:rgba(250,246,240,.97);display:none;align-items:center;justify-content:center;padding:var(--space-6);overflow:auto}
.rx-ok.on{display:flex}
.rx-ok-card{max-width:480px;width:100%;background:#fff;border-radius:var(--radius-md);box-shadow:var(--sombra-card);padding:var(--space-12) var(--space-8);text-align:center}
.rx-ok-card .rx-check{width:72px;height:72px;border-radius:50%;background:var(--sage-muted);color:var(--sage-texto);display:flex;align-items:center;justify-content:center;margin:0 auto var(--space-6)}
.rx-ok-card .rx-check svg{width:36px;height:36px}
.rx-ok-card h2{font:500 34px/1.15 var(--font-display);color:var(--ink);margin:0 0 var(--space-4)}
.rx-ok-card p{font:16px/1.6 var(--font-body);color:var(--texto-corpo);margin:0 0 var(--space-4)}
.rx-ok-card .mr-acoes{justify-content:center;margin-top:var(--space-6)}
.rx-ok-card .rx-ok-st{display:block;min-height:21px;font:14px/1.5 var(--font-body);color:var(--sage-texto);margin-top:var(--space-4)}
.rx-ok-card .rx-ok-st.erro{color:var(--terra-texto)}
@media (prefers-reduced-motion:no-preference){.rx-ok.on .rx-ok-card{animation:rxIn .35s ease-out}@keyframes rxIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}}
</style>'''
body='''<body data-slug="'''+SP.SLUG+'''" data-land="0">
<div class="rx-progresso mr-noprint" aria-hidden="true"><i id="rx-barra"></i></div>
<div class="mr-topo mr-acoes"><button class="mr-botao mr-botao-principal" id="imprimir" type="button">Imprimir ou salvar PDF</button><button class="mr-botao mr-botao-terciario" id="limpar" type="button">Limpar respostas</button><span class="mr-salvo" id="salvo">Suas respostas ficam salvas só neste navegador.</span></div>
<main class="mr-folha">
<header class="mr-cabecalho">
<img src="'''+logo+'''" alt="Lua Leite Nutricionista" width="220" height="72">
<p class="mr-crn">Nutricionista · CRN/DF 16507 · @lualeitenutri</p>
<span class="mr-eyebrow">Questionário de pré-consulta</span>
<h1>'''+SP.H1+'''</h1>
<hr class="mr-fio">
</header>
<div class="mr-intro">'''+SP.INTRO+'''<p>Reserve uns <strong>'''+getattr(SP,'TEMPO','15 minutos')+'''</strong> e responda com calma. As perguntas com <span class="rx-req">*</span> são obrigatórias. Se tiver dúvida em alguma, pode deixar em branco e a gente conversa na consulta. Suas respostas ficam salvas neste navegador enquanto você preenche, então dá para parar e continuar depois.</p></div>
<input type="hidden" data-k="data" id="f-data">
'''+corpo+envio.replace('Quando terminar, envie suas respostas em PDF direto para o Google Drive da Lua.','Quando terminar, envie suas respostas em PDF direto para a Lua. Se preferir, toque em “Salvar ou enviar o PDF” para guardar no celular ou me mandar pelo WhatsApp.').replace('Enviar para o Google Drive da Lua','Enviar minhas respostas').replace('<button class="mr-botao mr-botao-principal" type="button" id="mr-enviar" disabled>Enviar minhas respostas</button>','<div class="mr-acoes"><button class="mr-botao mr-botao-principal" type="button" id="mr-enviar" disabled>Enviar minhas respostas</button><button class="mr-botao mr-botao-secundario" type="button" id="rx-baixar">Salvar ou enviar o PDF</button></div>')+'\n'+rodape+'\n</main>\n<div class="rx-ok" id="rx-ok" role="dialog" aria-modal="true" aria-labelledby="rx-ok-t"><div class="rx-ok-card"><div class="rx-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div><h2 id="rx-ok-t">Recebi suas respostas!</h2><p id="rx-ok-txt">Obrigada! Seu questionário chegou direitinho para mim.</p><p>Na consulta a gente conversa sobre tudo com calma. Se quiser falar comigo antes, é só me chamar no WhatsApp: (61) 99318-5328.</p><div class="mr-acoes"><button class="mr-botao mr-botao-secundario" type="button" id="rx-ok-baixar">Salvar ou enviar o PDF</button><button class="mr-botao mr-botao-terciario" type="button" id="rx-ok-voltar">Voltar ao questionário</button></div><span class="rx-ok-st" id="rx-ok-st" aria-live="polite"></span><p style="margin:var(--space-6) 0 0;font-style:italic;font-family:var(--font-display);font-size:22px;color:var(--ink)">Com carinho, Lua</p></div></div>\n'
extra='''<script>
(function(){
var st=window.mrState||{};
var hoje=new Date(),d=document.getElementById('f-data');if(d&&!st.data){st.data=hoje.getFullYear()+'-'+('0'+(hoje.getMonth()+1)).slice(-2)+'-'+('0'+hoje.getDate()).slice(-2);window.mrSave&&window.mrSave()}
function resp(c){var k=c.dataset.q;if(c.dataset.tipo==='m'){return [].some.call(c.querySelectorAll('input'),function(i){return i.checked})}if(c.dataset.tipo==='r'){return !!st[k]}return !!String(st[k]||'').trim()}
function prog(){var cs=document.querySelectorAll('[data-q]'),n=0;cs.forEach(function(c){if(resp(c))n++});document.getElementById('rx-barra').style.width=(n/cs.length*100)+'%'}
prog();document.addEventListener('mr:mudou',function(){prog();document.querySelectorAll('.rx-falta').forEach(function(c){if(resp(c))c.classList.remove('rx-falta')})});
var bt=document.getElementById('mr-enviar');
var pdfPronto=null;
document.addEventListener('mr:mudou',function(){pdfPronto=null});
function nomeArq(){return (window.mrArquivo?window.mrArquivo():'''+repr(SP.TITULO)+''')+'.pdf'}
var ZAP='(61) 99318-5328';
function abrir(s){var url=URL.createObjectURL(pdfPronto),a=document.createElement('a');a.href=url;a.download=nomeArq();a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(url)},120000);
 s.textContent='Seu PDF foi salvo (no computador, fica na pasta Downloads). Se quiser, me mande pelo WhatsApp: '+ZAP+'.'}
function entregar(s){var f=null;try{f=new File([pdfPronto],nomeArq(),{type:'application/pdf'})}catch(e){}
 if(f&&navigator.canShare&&navigator.canShare({files:[f]})){
  return navigator.share({files:[f],title:nomeArq()}).then(function(){s.textContent='Pronto! Se ainda não mandou, me envie pelo WhatsApp: '+ZAP+'.'}).catch(function(e){
   if(e&&e.name==='NotAllowedError'){s.textContent='Seu PDF está pronto! Toque de novo em “Salvar ou enviar o PDF”.'}
   else if(!e||e.name!=='AbortError'){abrir(s)}})}
 abrir(s)}
function salvar(btn,s){
 if(!String(st.nome||'').trim()){s.textContent='Preencha o seu nome no começo do questionário antes de salvar o PDF.';s.classList.add('erro');document.getElementById('f-nome').scrollIntoView({block:'center'});return}
 s.classList.remove('erro');
 if(pdfPronto){entregar(s);return}
 if(!window.mrGerarPDF){s.textContent='Não consegui preparar o PDF. Use “Imprimir ou salvar PDF” no topo da página.';s.classList.add('erro');return}
 btn.disabled=true;s.textContent='Preparando o seu PDF…';
 window.mrGerarPDF().then(function(b64){var bin=atob(b64),u8=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)u8[i]=bin.charCodeAt(i);
  pdfPronto=new Blob([u8],{type:'application/pdf'});btn.disabled=false;return entregar(s)})
 .catch(function(e){console.error(e);s.textContent='Não consegui gerar o PDF agora. Use “Imprimir ou salvar PDF” no topo da página.';s.classList.add('erro')})
 .then(function(){btn.disabled=false})}
var stOk={set textContent(t){document.getElementById('rx-ok-st').textContent=t},get classList(){return document.getElementById('rx-ok-st').classList}};
var bx=document.getElementById('rx-baixar');
if(bx)bx.addEventListener('click',function(){salvar(bx,document.getElementById('mr-status'))});
var ok=document.getElementById('rx-ok');
window.rxSucesso=function(){var n=String(st['''+repr(SP.AGRADECE)+''']||st.nome||'').trim().split(/\\s+/)[0];document.getElementById('rx-ok-txt').textContent=(n?'Obrigada, '+n+'! ':'Obrigada! ')+'Seu questionário chegou direitinho para mim.';document.getElementById('rx-ok-st').textContent='';ok.classList.add('on');document.getElementById('rx-ok-voltar').focus()};
document.getElementById('rx-ok-voltar').addEventListener('click',function(){ok.classList.remove('on')});
document.getElementById('rx-ok-baixar').addEventListener('click',function(){var b=this,aberto=!pdfPronto;if(aberto)ok.classList.remove('on');salvar(b,stOk);if(aberto){var w=setInterval(function(){if(!document.querySelector('.mr-pdf-capa')){clearInterval(w);ok.classList.add('on')}},300)}});
document.addEventListener('keydown',function(e){if(e.key==='Escape')ok.classList.remove('on')});
if(bt)bt.addEventListener('click',function(ev){var falta=[].filter.call(document.querySelectorAll('[data-req]'),function(c){return !resp(c)});
 document.querySelectorAll('.rx-falta').forEach(function(c){c.classList.remove('rx-falta')});
 if(falta.length){ev.stopImmediatePropagation();falta.forEach(function(c){c.classList.add('rx-falta')});
  var s=document.getElementById('mr-status');s.textContent=(falta.length===1?'Falta 1 pergunta obrigatória':'Faltam '+falta.length+' perguntas obrigatórias')+'. Elas estão marcadas em rosa.';s.classList.add('erro');
  falta[0].scrollIntoView({behavior:'smooth',block:'center'});}},true);
})();
</script>
'''
# o script de envio usa 'mr:pronto'; o extra precisa vir depois do framework, antes do envio (captura)
i=scripts.index('<script>\n(function(){\nvar URL_DRIVE')
scripts=scripts[:i]+extra+scripts[i:]
scripts=scripts.replace("msg('Enviado! Seu PDF foi salvo na pasta \"'+j.pasta+'\". Obrigada.')","msg('Enviado! Suas respostas chegaram para a Lua.');window.rxSucesso&&window.rxSucesso()")
assert 'rxSucesso' in scripts
assert 'id="rx-baixar"' in body
out=head+css+'\n</head>\n'+body+scripts
import os;os.makedirs(BASE+SP.SLUG,exist_ok=True)
open(BASE+SP.SLUG+'/index.html','w',encoding='utf-8').write(out)
print(sum(len(q) for _,_,q in S),'perguntas', len(out))
