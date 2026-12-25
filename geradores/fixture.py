# dados provisórios só para testar o motor do app
import json,sys
sys.path.insert(0,sys.argv[1]); out=sys.argv[2]
from familias import FAM
from focos import CX,EXTRA
cx=lambda b:[round(b[0],4),round(b[1],4),round(b[2]-b[0],4),round(b[3]-b[1],4)]
from PIL import Image
P=[];D=[];R=[]
P+= [dict(id='rafael',nome='Rafael Gambaro Farjallat',curto='Rafael',ramo='voce',vivo=1,nivel=0,mae='daliana',col=2,rel='você',sexo='m'),
     dict(id='daliana',nome='Daliana Gambaro Farjallat',curto='Daliana',ramo='voce',vivo=1,nivel=0,mae='marinez',col=1,rel='mãe',sexo='f'),
     dict(id='marinez',nome='Marinez Barreiro Gambaro',curto='Marinez',ramo='voce',vivo=1,nivel=0,col=0,rel='avó materna',sexo='f')]
R.append(dict(id='voce',nome='Sua linha',menu='Sua linha',nota='nota provisória',raizes=['marinez']))
for f in FAM:
    y,txt=f['d']; doc='h-'+f['k']; img=f"hospedaria-{f['l']}-{f['p']}.jpg"; w,h=Image.open(out+'/img/'+img).size
    chefe=next((m[0] for m in f['g'] if m[3]=='h')); mul=next((m[0] for m in f['g'] if m[3]=='m'),None); mae=next((m[0] for m in f['g'] if m[3]=='mae'),None)
    for i,n,a,pp,s,x in f['g']:
        p=dict(id=i,nome=n,ramo=f['k'],sexo=s,nivel=3,n=dict(ano=y-a,txt=f'c. {y-a}'),ate=y+12,eventos=[dict(ano=y,txt=txt,oque=f'Entra na Hospedaria com {a} anos.',doc=doc,lugar='sp',marco=1)],texto=['Texto provisório.'])
        if pp=='m': p['conj']=[chefe]; p['sangue']=False
        if pp=='nora': p['conj']=[x['com']]; p['sangue']=False
        if pp=='mae': p['sangue']=False
        if pp=='f': p['pai']=chefe; p['mae']=mul
        if pp=='h' and mae: p['mae']=mae
        if pp=='neto': p['pai'],p['mae']=x['pais']
        P.append(p)
    R.append(dict(id=f['k'],nome=f['t'],menu=f"{f['t']}, {y}",nota=f"{f['v']}, {txt}",raizes=[mae or chefe]))
    D.append(dict(id=doc,titulo=f"Chegada de {f['t']}",tipo='Livro de matrícula',data=txt,ano=y,img=img,w=w,h=h,arquivo='Museu da Imigração, São Paulo',ref=f"Livro {f['l']}, página {f['p']}, família {f['f']}",url='https://www.museudaimigracao.org.br/',resumo='Resumo provisório.',gente=[m[0] for m in f['g']],lugar='sp',nivel=3,rec=f['k']+'.jpg',rw=Image.open(out+'/img/r/'+f['k']+'.jpg').width,rh=Image.open(out+'/img/r/'+f['k']+'.jpg').height,focos=[dict(nome='A família',cx=cx(CX[f['k']][1]))]+[dict(nome=n,cx=cx(b)) for n,b in EXTRA.get(f['k'],[])],texto={'Original':'linha 1\nlinha 2','Português':'linha 1'}))
L=[dict(id='noale',nome='Noale',regiao='Vêneto, Itália',lon=12.071,lat=45.551,texto='x'),dict(id='genova',nome='Gênova',regiao='Ligúria, Itália',lon=8.934,lat=44.405,texto='x'),
   dict(id='santos',nome='Santos',regiao='São Paulo, Brasil',lon=-46.33,lat=-23.96,texto='x'),dict(id='sp',nome='São Paulo',regiao='São Paulo, Brasil',lon=-46.616,lat=-23.549,texto='x'),
   dict(id='campinas',nome='Campinas',regiao='São Paulo, Brasil',lon=-47.06,lat=-22.905,texto='x'),dict(id='itapira',nome='Itapira',regiao='São Paulo, Brasil',lon=-46.82,lat=-22.436,texto='x')]
X=dict(voce='rafael',ramos=R,pessoas=P,docs=D,lugares=L,voos=[dict(nome='A travessia',ids=['noale','genova','santos','sp']),dict(nome='Vêneto',ids=['noale']),dict(nome='Interior paulista',ids=['sp','campinas','itapira'])],
 rotas=[[[8.93,44.4],[3,41],[-5.6,35.95],[-17,28],[-25,14],[-33,-6],[-38,-20],[-46.33,-23.96]]],municipios=['Noale','Campinas','Valinhos','Itapira'],
 relatos=[dict(ano=1888,sub='1º de junho',doc='h-giobatta',titulo='Sete filhas',texto='Texto provisório da história.',gente=['giobatta','emilia'])],
 capitulos=[dict(titulo='Capítulo de teste',quando='1888',blocos=['Um parágrafo com {p:giobatta|Gio Batta} e nota.{^h-giobatta}',dict(doc='h-giobatta',legenda='Legenda')])],
 pendencias=[dict(titulo='Pergunta',texto='Resposta')],
 textos=dict(aviso='<h1>Título provisório</h1><p>Texto provisório.</p>',acervo='Texto provisório',histTitulo='Os Gambaro',histAbre='Abertura provisória'))
open(out+'/dados.js','w').write('window.DADOS='+json.dumps(X,ensure_ascii=False)+';\n')
print(len(P),len(D))
