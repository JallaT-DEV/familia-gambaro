# monta dados.js + gambaro.ged + arquivo/*.md a partir de base.py, com checagens de coerência
import json,sys,os,re
D0,OUT=sys.argv[1:3]; sys.path.insert(0,D0)
from PIL import Image
import base as B
erros=[]; aviso=[]
P={p['id']:p for p in B.PESSOAS}; D={d['id']:d for d in B.DOCS}; L={l['id']:l for l in B.LUGARES}; R={r['id']:r for r in B.RAMOS}
if len(P)!=len(B.PESSOAS): erros.append('id de pessoa repetido: '+str([i for i in P if sum(q['id']==i for q in B.PESSOAS)>1]))
if len(D)!=len(B.DOCS): erros.append('id de documento repetido')
ano=lambda x:(x or {}).get('ano')
MESN={m:i+1 for i,m in enumerate('janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split())}
def chave(d):
    m=re.search(r'(?:(\d+)º? de )?(\w+) de (\d{4})',d.get('data') or '')
    return (d['ano'],MESN.get(m[2],0) if m else 0,int(m[1] or 0) if m else 0)
B.DOCS.sort(key=chave); D={d['id']:d for d in B.DOCS}
def recorta(img,cx,nome):
    a=Image.open(f"{OUT}/img/{img}").convert('RGB'); w,h=a.size; x,y,l,k=cx
    c=a.crop((int(x*w),int(y*h),int(min(1,x+l)*w),int(min(1,y+k)*h))); c.thumbnail((1500,1500),Image.LANCZOS); os.makedirs(OUT+'/img/r',exist_ok=True); c.save(f'{OUT}/img/r/{nome}',quality=84,optimize=True)
for nome,(img,cx) in getattr(B,'RECORTES',{}).items(): recorta(img,cx,nome)
for d in B.DOCS:
    if d.get('img'):
        f=f"{OUT}/img/{d['img']}"
        if not os.path.exists(f): erros.append('sem imagem '+f); continue
        d['w'],d['h']=Image.open(f).size
        if d.get('rcx'): recorta(d['img'],d.pop('rcx'),d['rec'])
        t=f"{OUT}/img/t/{d['img']}"; os.makedirs(os.path.dirname(t),exist_ok=True)
        if not os.path.exists(t) or os.path.getmtime(t)<os.path.getmtime(f): a=Image.open(f).convert('RGB'); a.thumbnail((640,640)); a.save(t,quality=80,optimize=True)
        if d.get('rec'):
            g=f"{OUT}/img/r/{d['rec']}"
            if os.path.exists(g): d['rw'],d['rh']=Image.open(g).size
            else: erros.append('sem recorte '+g)
        for f in d.get('focos',[]):
            if not all(0<=v<=1 for v in f['cx']): erros.append(f"foco fora da página: {d['id']} {f}")
    for g in d.get('gente',[]):
        if g not in P: erros.append(f"{d['id']}: pessoa inexistente {g}")
    if d.get('lugar') and d['lugar'] not in L: erros.append(f"{d['id']}: lugar {d['lugar']}")
    for k in('titulo','data','ano','arquivo','ref','url','resumo','nivel'):
        if not d.get(k) and d.get(k)!=0 and not(k=='nivel' and d.get('ctx')): aviso.append(f"{d['id']} sem {k}")
for p in B.PESSOAS:
    i=p['id']
    if p['ramo'] not in R: erros.append(f'{i}: ramo {p["ramo"]}')
    for k in('pai','mae'):
        if p.get(k) and p[k] not in P: erros.append(f'{i}: {k} {p[k]}')
        if p.get(k) in P and ano(p.get('n')) and ano(P[p[k]].get('n')):
            dif=ano(p['n'])-ano(P[p[k]]['n'])
            if dif<14 or dif>(52 if k=='mae' else 75): aviso.append(f'{i}: diferença de idade para {k} = {dif}')
    for c in p.get('conj',[]):
        if c not in P: erros.append(f'{i}: cônjuge {c}')
    if ano(p.get('n')) and ano(p.get('m')) and not 0<=ano(p['m'])-ano(p['n'])<=102: erros.append(f'{i}: vida impossível')
    if p.get('vivo') and (p.get('n') or p.get('m') or p.get('eventos')): erros.append(f'{i}: pessoa viva com dados')
    if not p.get('vivo') and not ano(p.get('n')) and not ano(p.get('m')): erros.append(f'{i}: sem data nenhuma para desenhar')
    ds=[d['id'] for d in B.DOCS if i in d.get('gente',[])]
    if p['nivel']==3 and not ds: aviso.append(f'{i}: nível 3 sem documento ligado')
    for e in p.get('eventos',[]):
        if e.get('doc') and e['doc'] not in D: erros.append(f'{i}: doc {e["doc"]}')
        if e.get('lugar') and e['lugar'] not in L: erros.append(f'{i}: lugar {e["lugar"]}')
    p['eventos']=sorted(p.get('eventos',[]),key=lambda e:e['ano'])
txt=json.dumps([B.CAPITULOS,B.RELATOS,B.PENDENCIAS,B.PESSOAS,B.DOCS,B.LUGARES],ensure_ascii=False)
for t,i in re.findall(r'\{([pd]):([\w-]+)\|',txt):
    if i not in (P if t=='p' else D): erros.append(f'marca quebrada {t}:{i}')
for i in re.findall(r'\{\^([\w-]+)\}',txt):
    if i not in D: erros.append('nota quebrada '+i)
# grupos do acervo e ordem dos fatos dentro do ano
FAMILIA={'h-giov','h-candido','h-raimondo13','obito-1888','obito-1881','folha-giov','folha-giov-2','folha-candido','folha-candido-2','jf-1891','jornal-inauguracao','jornal-moradores','foto-eleuterio','arvore-joao','arvore-raimondo','arvore-fs','cas-1895','cas-1908','josepha-1893','josepha-1913','luiza-1913','joao-1914','geralda-1916','cas-1901','messias-1902','mendonca-1903','antonio-1921','regina-1921','camillo-1922','nasc-1911','cas-1900','cas-1915','regina-m-1918','antonio-1919','anna-1927'}
NOME={'rosara-1060','milao-1090','genova-1144','veneza-1301','genova-1389','chioggia-1425','veneza-1451','mattioli-1712','boerio','casaccia'}
for d in B.DOCS: d['grupo']='familia' if d['id'] in FAMILIA else 'nome' if d['id'] in NOME else 'moniego' if d['id'].startswith('mon-') or d['id']=='sal-1814' else 'outras'
MESES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
def quando(ano,t):
    m=next((k+1 for k,x in enumerate(MESES) if x in (t or '')),0); d=re.match(r'(\d{1,2})º? de',t or '')
    return round(ano+(m*31+(int(d[1]) if d else 0))/420,4)
for p in B.PESSOAS:
    for e in p.get('eventos',[]): e['k']=quando(e['ano'],e.get('txt'))
for d in B.DOCS: d['k']=quando(d['ano'],d.get('data'))
for r in B.RAMOS:
    for i in r.get('ordem',[])+r['raizes']:
        if i not in P: erros.append(f"ramo {r['id']}: {i}")
    if r.get('ordem') and not r.get('atalho'):
        fora=[p['id'] for p in B.PESSOAS if p['ramo']==r['id'] and p['id'] not in r['ordem']]
        if fora: erros.append(f"ramo {r['id']}: fora da ordem {fora}")
VIVOS=[p['nome'] for p in B.PESSOAS if p.get('vivo')]
for p in B.PESSOAS:
    if p.get('vivo') and p.get('falta'): erros.append('pessoa viva com falta: '+p['id'])
for m in re.findall(r'Provisório|undefined|None|TODO|\?\?\?',txt+json.dumps(B.TEXTOS,ensure_ascii=False)): erros.append('texto por fazer: '+m)
for r in B.RELATOS:
    if r.get('doc') and r['doc'] not in D: erros.append('relato '+r['titulo'])
    for g in r.get('gente',[]):
        if g not in P: erros.append('relato '+r['titulo']+' '+g)
for c in B.CAPITULOS:
    for b in c['blocos']:
        if isinstance(b,dict) and (b['doc'] not in D or not os.path.exists(f"{OUT}/img/{b.get('recorte') or D[b['doc']]['img']}")): erros.append(f"figura {c['titulo']} {b['doc']}")
for a in aviso: print('aviso:',a)
for e in erros: print('ERRO:',e)
if erros: sys.exit(1)
X=dict(voce=B.VOCE,ramos=B.RAMOS,pessoas=B.PESSOAS,docs=B.DOCS,lugares=B.LUGARES,voos=B.VOOS,rotas=B.ROTAS,municipios=B.MUNICIPIOS,relatos=B.RELATOS,capitulos=B.CAPITULOS,pendencias=B.PENDENCIAS,pontes=getattr(B,'PONTES',[]),textos=B.TEXTOS)
open(OUT+'/dados.js','w').write('window.DADOS='+json.dumps(X,ensure_ascii=False,separators=(',',':'))+';\n')
# GEDCOM 5.5.1
import ged
nfam=ged.escreve(B,OUT+'/gambaro.ged')
usa={d['img'] for d in B.DOCS if d.get('img')}; rec={d['rec'] for d in B.DOCS if d.get('rec')}|{b['recorte'][2:] for c in B.CAPITULOS for b in c['blocos'] if isinstance(b,dict) and b.get('recorte')}
sobra=[x for x in os.listdir(OUT+'/img') if x.endswith('.jpg') and x not in usa]+['r/'+x for x in os.listdir(OUT+'/img/r') if x not in rec]+['t/'+x for x in os.listdir(OUT+'/img/t') if x not in usa]
if sobra: print('sobram em img/:',sobra)
print(f'{len(P)} pessoas, {len(D)} documentos ({sum(bool(d.get("img")) for d in B.DOCS)} com imagem), {len(L)} lugares, {len(B.RAMOS)} ramos, {nfam} famílias no GEDCOM')
