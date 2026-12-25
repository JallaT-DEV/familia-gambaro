# gera a pasta pesquisa/ (markdown, nomes de arquivo do autoresearch-genealogy) a partir de base.py já validado
import sys,os,re
D0,OUT=sys.argv[1:3]; sys.path.insert(0,D0)
import base as B
HOJE='2026-12-24'
P={p['id']:p for p in B.PESSOAS}; D={d['id']:d for d in B.DOCS}; L={l['id']:l for l in B.LUGARES}
SINAL={3:'comprovado',2:'provável',1:'hipótese',0:'informado pela família',None:'contexto'}
from trocas_registro import TRECHOS,TITULOS
limpa=lambda t:re.sub(r'\{\^[\w-]+\}','',re.sub(r'\{[pd]:[\w-]+\|([^}]+)\}',r'\1',t or ''))
cel=lambda t:limpa(str(t or '')).replace('|','/').replace('\n',' ')
def cab(tipo,tags): return f'---\ntype: {tipo}\ncreated: 2026-12-23\nupdated: {HOJE}\ntags: [{", ".join(["genealogy"]+tags)}]\n---\n\n'
def grava(n,t):
    f=os.path.join(OUT,n); os.makedirs(os.path.dirname(f) or OUT,exist_ok=True); open(f,'w',encoding='utf-8').write(t.rstrip()+'\n')
def dt(p):
    if p.get('vivo'): return 'datas omitidas'
    n,m=(p.get('n') or {}).get('txt'),(p.get('m') or {}).get('txt'); return ' a '.join(x for x in(n and 'n. '+n,m and 'm. '+m) if x)
# árvore
o=cab('tree',['tree'])+'# Árvore\n\nGrau de prova por pessoa. Um vínculo entre gerações só é “comprovado” quando um documento nomeia as duas pontas. Entre parênteses, ao lado do pai ou da mãe, vai a palavra “provável” ou “hipótese” quando o vínculo ainda não chegou lá.\n'
for r in B.RAMOS:
    o+=f"\n## {r['nome']}\n\n{cel(r.get('nota'))}\n\n| Pessoa | Datas | Pai | Mãe | Prova | Documentos |\n|---|---|---|---|---|---|\n"
    for p in ([P[i] for i in r['ordem']] if r.get('ordem') else [p for p in B.PESSOAS if p['ramo']==r['id']]):
        q=lambda k:(P[p[k]]['nome']+{1:' (hipótese)',2:' (provável)'}.get(p.get('eloPais'),'')) if p.get(k) else ''
        o+=f"| {cel(p['nome'])} | {dt(p)} | {cel(q('pai'))} | {cel(q('mae'))} | {SINAL[p['nivel']]} | {', '.join('[['+d['id']+']]' for d in B.DOCS if p['id'] in d.get('gente',[]))} |\n"
grava('Family_Tree.md',o)
# linha do tempo
o=cab('reference',['timeline','chronology'])+'# Linha do tempo\n\n| Data | Fato | Pessoa | Lugar | Fonte |\n|---|---|---|---|---|\n'
MESES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
def k(e):
    t=e.get('txt') or ''; m=next((i+1 for i,x in enumerate(MESES) if x in t),0); d=re.match(r'(\d{1,2})º? de',t); return e['ano'],m,int(d[1]) if d else 0
ev=sorted(((e,p) for p in B.PESSOAS for e in p.get('eventos',[])),key=lambda x:k(x[0]))
for e,p in ev: o+=f"| {e.get('txt') or e['ano']} | {cel(e['oque'])} | {cel(p['nome'])} | {cel(L[e['lugar']]['nome']) if e.get('lugar') else ''} | {'[['+e['doc']+']]' if e.get('doc') else ''} |\n"
grava('Timeline.md',o)
# perguntas
o=cab('reference',['research','open-questions'])+'# Perguntas abertas\n'
for i,q in enumerate(B.PENDENCIAS,1): o+=f"\n## {i}. {q['titulo']}\n\n{limpa(q['texto'])}\n"
grava('Open_Questions.md',o)
# registro de pesquisa
o=cab('reference',['research','log'])+f'# Registro de pesquisa\n\nBuscas feitas em 23 e 24 de dezembro de 2026, com e sem resultado.\n'
for g,itens in getattr(B,'REGISTRO',[]):
    o+=f'\n## {g}\n'
    for x in itens:
        o+=f"\n### {TITULOS.get(limpa(x['alvo']),limpa(x['alvo']))}\n\n"+''.join(f"- **{r}**: {limpa(x[k])}\n" for r,k in(('Consulta','consulta'),('Fonte','fonte'),('Resultado','resultado'),('O que isso significa','implica'),('Próximo passo','proximo')) if x.get(k))
for a,b in TRECHOS:
    if a not in o: print('registro: trecho não achado:',a[:80])
    o=o.replace(a,b)
o=o.replace('WebSearch','Busca na web')
for m in re.findall(r'\b(?:acervos|noale|veneto|jornais|ponte|sobrenome|livros)-\d+|\bstrong_signal|\bmoderate_signal|\bspeculative|\bfoglio\b|robots\.txt',o): print('registro: sobrou código ou jargão:',m)
grava('Research_Log.md',o)
# fontes
o=cab('reference',['sources'])+'# Fontes\n\n| Id | Documento | Data | Arquivo | Referência | Prova |\n|---|---|---|---|---|---|\n'
for d in sorted(B.DOCS,key=lambda d:d['ano']):
    o+=f"| [[{d['id']}]] | {cel(d['titulo'])} | {cel(d['data'])} | {cel(d['arquivo'])} | {cel(d.get('ref'))} | {SINAL[d['nivel']]} |\n"
    t=cab('source',['source'])+f"# {d['titulo']}\n\n{limpa(d['resumo'])}\n\n- **Tipo**: {d['tipo']}\n- **Data**: {d['data']}\n- **Arquivo**: {d['arquivo']}\n- **Referência**: {d.get('ref','')}\n- **Link**: {d.get('url','')}\n- **Prova**: {SINAL[d['nivel']]}\n"
    if d.get('img'): t+=f"- **Imagem**: ../../gambaro/img/{d['img']}\n"
    if d.get('gente'): t+='- **Pessoas**: '+', '.join(P[g]['nome'] for g in d['gente'])+'\n'
    for k,v in(d.get('texto') or {}).items(): t+=f'\n## {k}\n\n'+'\n'.join('> '+x if x else '>' for x in v.split('\n'))+'\n'
    grava(f"sources/{d['id']}.md",t)
grava('Sources.md',o)
for x in os.listdir(os.path.join(OUT,'sources')):
    if x.endswith('.md') and x[:-3] not in D: print('órfão:',x)
n=sum(len(f) for _,_,f in os.walk(OUT)); print(n,'arquivos em',os.path.basename(OUT.rstrip('/')))
