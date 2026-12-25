# pessoas das outras famílias registradas na Hospedaria (gerado a partir da tabela FAM)
from familias import FAM
from hosp import DOCS
DOC={d['id']:d for d in DOCS}
RAMO={ # título do ramo, nota
 'giobatta':('Gio Batta e as sete filhas','Fanfulla, 1888; mandados para Valinhos'),'pietro':('Pietro e Annunziata','San Gottardo, 1896; provavelmente de Villadose, a caminho de Sousas, em Campinas'),
 'celeste':('Celeste e Teresa','Fortunata R., 1888; doze pessoas'),'vittorio':('Vittorio e Regina','Matteo Bruzzo, 1893'),
 'lorenzo':('Lorenzo e Teresa','Manilla, 1891; provavelmente de Boara Polesine'),'flamino':('Flamino e Giulia','San Giorgio, 1888'),'salvatore':('Salvatore e Rosario','1887; entraram sem família'),
 'guglielmo':('Guglielmo','Manilla, 1891; entrou sozinho'),'marciliano':('Marciliano','Vapor Rio de Janeiro, 1892; entrou sozinho'),'jose':('José e Conceição','Satellite, 1896; família espanhola')}
# o que se descobriu depois da chegada: (parágrafos do chefe, o que falta)
SABE={
 'giobatta':(['Deve ter vindo de Villadose, na província de Rovigo. Um Giovanni Battista Gambaro de lá, casado com Maria Palugan, teve filhas chamadas Cesira e Cesarina nas idades certas; Cesarina seria a “Cesicana” do livro. Um ponto não fecha: o casal teve também Giuditta, em 1876, e ela não está na lista. É provável, não provado.'],'O nascimento de Cesira em Villadose, em 18 de maio de 1872, visto na imagem do livro, e não só no índice.'),
 'pietro':(['A {d:gottardo-lista|lista de bordo} dá o destino do casal: o Arraial dos Souzas, hoje Sousas, em Campinas.','Muito provavelmente são o Pietro Gambaro e a Annunziata Mandruzzato que casaram em 16 de outubro de 1892 e nasceram em Villadose, na província de Rovigo. Índices de registros paulistas trazem um casal Pedro Gambaro e Maria Mandruzato, que devem ser eles, com a filha Luiza, nascida em Campinas em 1909. Um ponto não fecha: o casal de Villadose teve uma filha, Giovanna, em fevereiro de 1895, e ela não está na lista do navio.'],'A imagem do casamento de 1892 e a do nascimento de Luiza. Até agora só vimos os índices.'),
 'celeste':(['Deve ter vindo de San Martino di Venezze, na província de Rovigo: o índice do registro civil de lá tem um Antonio, alfaiate, filho de Celeste Gambaro e Teresa Cavecchio e marido de Filomena Pellegrini. A família parece ter ido para Piracicaba, onde o sobrenome aparece por todo o século XX. Um ponto não fecha: o índice de um casamento em Piracicaba traz Paschoalina, filha de Antonio e Filomena, nascida na Itália em 1888, e ela não está no livro da Hospedaria.'],'Os casamentos dos netos nos livros de Piracicaba, a partir de 1900.'),
 'vittorio':(['Pode ser o {d:jornal-1908|operário que morreu em 1908} numa explosão no Brás. O nome e a idade combinam, e uma {d:jornal-1946|Regina, viúva de Vitorio}, morreu em São Paulo em 1946 deixando um filho Dante. Mas Geremia, de 3 anos em 1893, não está entre os filhos dela. É hipótese: falta o óbito.'],'O óbito de 29 de fevereiro de 1908 no cartório do Brás. Ele deve dizer a origem, a mulher e os filhos.'),
 'lorenzo':(['Muito provavelmente é o Lorenzo que declarou, em 17 de abril de 1891, que ia de {d:boara-1891|Boara Polesine} para São Paulo com Teresa, Rosa, Emilia e dois menores. A idade dele e os nomes dos pequenos não batem. A mulher, a filha Rosa e o total de seis pessoas, sim. O registro de Boara não diz o navio, mas outras oito famílias dele entraram na Hospedaria no mesmo dia que Lorenzo, vindas no Manilla.'],'O casamento de Lorenzo e Teresa em Boara Polesine, por volta de 1875.'),
 'flamino':(['Uma árvore on-line fala de um Flaminio Gambaro ligado a Salzano, com filhos Attilio, de 1883, e Maria, de 1886, e outro nascido em Campinas em 1891. A mulher tem outro nome lá, Luiza Vedovatto. Não conseguimos reabrir essa árvore para conferir. Fica como pista.'],'O nascimento de Attilio, por volta de 1883. Vale procurar primeiro em Salzano.'),
 'salvatore':([],'O óbito ou o casamento de Salvatore. Sem família na lista, só um registro posterior dirá de onde veio.'),
 'guglielmo':([],'O casamento dele em São Paulo ou no interior, por volta de 1900.'),
 'marciliano':([],'Um registro posterior de Marciliano Gambaro ou de Massimiliano Gambari, com o sobrenome escrito com clareza.'),
 'jose':([],'O porto de embarque na Espanha, na lista de bordo do Satellite.')}
EV=lambda ano,txt,oque,doc,lugar:dict(ano=ano,txt=txt,oque=oque,doc=doc,lugar=lugar,marco=0)
MAIS={'giobatta':[EV(1888,'junho de 1888','O livro marca o destino: Valinhos, com Cândido Campos Novaes.','h-giobatta','valinhos')],'pietro':[EV(1896,'janeiro de 1896','A lista de bordo marca o destino: Arraial dos Souzas.','gottardo-lista','sousas')]}
MAIS_ANTES={'pietro':[EV(1895,'7 de dezembro de 1895','Está na lista do San Gottardo, que sai de Gênova.','gottardo-lista','genova')],'annunziata':[EV(1895,'7 de dezembro de 1895','Está na lista do San Gottardo, que sai de Gênova.','gottardo-lista','genova')],'lorenzo':[EV(1891,'17 de abril de 1891','Declara em Boara Polesine que vai para São Paulo. É provável que seja ele.','boara-1891','boara')]}
REL={'h':'chefe da família','m':'mulher de {c}','f':('filho','filha'),'mae':'mãe de {c}','nora':'nora de {c}','x':'entrou junto com {c}','k':('sobrinho ou neto','sobrinha ou neta')}
NASC={'pietro':1869,'annunziata':1872} # a lista do navio é de 1895
DEDUZ={'jose-2':'filho','raphael':'filho','conceicao-2':'filha','joaquina':'filha'}
PESSOAS=[];RAMOS=[]
def familia(f):
    y,data=f['d']; doc='h-'+f['k']; g=f['g']
    chefe=next(m for m in g if m[3]=='h'); mul=next((m[0] for m in g if m[3]=='m'),None); mae=next((m[0] for m in g if m[3]=='mae'),None); c1='Gio Batta' if chefe[1].startswith('Gio Batta') else chefe[1].split()[0]
    vap=f", vapor {f['v']}" if f['v'] else ''
    out=[]
    for i,n,a,pp,s,x in g:
        tem='Gambaro' in n; rel=REL[pp]; rel=rel[s=='f'] if isinstance(rel,tuple) else rel.format(c=c1)
        if i=='salvatore': rel='entrou junto com Rosario'
        if pp in('f','k'): rel+=f' de {c1}'
        if len(g)==1: rel='entrou sozinho'
        quando=f"aos {a} anos" if a>1 else ('com 1 ano' if a else 'ainda bebê')
        p=dict(id=i,nome=n if tem else 'Rosario, sem sobrenome no livro' if i=='rosario' else f'{n}, {rel}',curto=n,ramo=f['k'],sexo=s,nivel=2 if f['k']=='jose' and i!='conceicao' else 3,rel=rel,n=dict(ano=NASC.get(i,y-a),txt=f'c. {NASC.get(i,y-a)}'),
               eventos=[dict(ano=y,txt=data,oque=f"Entra na Hospedaria de São Paulo {quando}{vap}".rstrip(".")+".",doc=doc,lugar='sp',marco=1)],texto=[])
        if pp=='h':
            t,falta=SABE[f['k']]; p['texto']=[DOC[doc]['resumo']]+t; p['falta']=falta
        if pp=='k': p['texto'].append('O livro escreve “Sobr.”, sobrinho. Pela posição na lista, deve ser neto de Celeste; o registro não diz quem são os pais.' if s=='m' else 'O livro escreve “Sobr.”, sobrinha. Pela posição na lista, deve ser neta de Celeste; o registro não diz quem são os pais.')
        if pp in('m','nora','mae','x'): p['sangue']=False
        if pp=='m': p['conj']=[chefe[0]]
        if pp=='nora': p['conj']=[x['com']]; p['texto'].append(f"O livro só diz que é nora de Celeste. Deve ser a mulher de {next(m[1] for m in g if m[0]==x['com']).split()[0]}, porque aparece logo depois dele na lista.")
        if pp=='f': p['pai']=chefe[0]; p['mae']=mul
        if i in DEDUZ:
            p['eloPais']=2; p['texto'].append(f'O livro só escreve o parentesco ao lado de Dolores. Pela posição na lista, deve ser {DEDUZ[i]} de José e Conceição.'+(' A coluna do sexo marca M; deve ser engano, porque o nome Joaquina está claro.' if i=='joaquina' else ''))
        if pp=='h' and mae: p['mae']=mae
        p['eventos']=MAIS_ANTES.get(i,[])+p['eventos']+MAIS.get(i,[])
        DOC[doc]['gente'].append(i); out.append(p)
    return out,(mae or chefe[0])
FM={f['k']:f for f in FAM}
for k,(t,nota) in RAMO.items():
    ps,raiz=familia(FM[k]); PESSOAS+=ps
    raizes=[raiz]+[q['id'] for q in ps if q['rel'].startswith('entrou junto')]
    RAMOS.append(dict(id=k,nome=t,menu=f"{t}, {FM[k]['d'][0]}",nota=nota,raizes=raizes))
