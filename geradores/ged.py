# escreve gambaro.ged (GEDCOM 5.5.1) a partir de base.py já validado
import re
MES=dict(janeiro='JAN',fevereiro='FEB',março='MAR',abril='APR',maio='MAY',junho='JUN',julho='JUL',agosto='AUG',setembro='SEP',outubro='OCT',novembro='NOV',dezembro='DEC')
PLAC={'noale':'Noale, Venezia, Itália','moniego':'Moniego, Noale, Venezia, Itália','scorze':'Scorzè, Venezia, Itália','vigonza':'Pionca, Vigonza, Padova, Itália','monta':'Montà, Padova, Itália','padova':'Padova, Itália','campinas':'Campinas, São Paulo, Brasil','ourofino':'Ouro Fino, Minas Gerais, Brasil','montesiao':'Monte Sião, Minas Gerais, Brasil','santarita':'Santa Rita de Caldas, Minas Gerais, Brasil','selvazzano':'Selvazzano, Padova, Itália'}
ONDE={('giacomina','BIRT'):'Altichiero, Padova, Itália',('giuseppe-ca','BIRT'):'Legnaro, Padova, Itália',('maria-ca','BIRT'):'Ponte San Nicolò, Padova, Itália',('luigi-b','DEAT'):'Brentelle, Padova, Itália'}
# nome de nascimento primeiro, nome de casada depois
NOMES={'marinez':['Marinez /Barreiro/','Marinez Barreiro /Gambaro/'],'daliana':['Daliana /Gambaro/','Daliana Gambaro /Farjallat/']}
CITA={'jornal-1908':(1,'Hipótese: pode ser outro Vittorio'),'jornal-1946':(1,'Hipótese: pode ser outra família'),
 'boara-1891':(2,'Muito provável, não provado: nenhum registro junta a família de Boara com a da Hospedaria'),
 'obito-1881':(2,'Provável: o boletim não diz o nome dos pais, mas a data é a mesma da folha de família'),
 'arvore-joao':(1,'Árvore on-line, sem documento'),'arvore-raimondo':(1,'Árvore on-line, sem documento'),'arvore-fs':(1,'Árvore on-line coletiva'),'cas-1895':(1,'Só o índice, sem a imagem'),'anna-1927':(1,'Só o índice, sem a imagem'),'nasc-1911':(2,'Registro original; que Giovanni seja João, marido de Geralda, é provável')}
NOTA={'joao':'Grau de prova: a família confirma o nome e o filho Raimundo; o nascimento e os pais vêm do registro de Pádua, de 1911, que é provavelmente o dele; a morte vem de uma árvore on-line',
 'geralda':'Grau de prova: a família confirma o nome e o filho Raimundo; o nascimento e os pais vêm do batismo de 1916, que é provavelmente o dela; a morte vem de uma árvore on-line'}
MAIS={'raimondo':'Na folha de Pádua, o filho desta idade se chama Giacomo, nascido em 24 de outubro de 1867. Deve ser ele: o casamento de 1908 diz que Raimondo nasceu em Noale, filho dos mesmos pais',
 'marciliano':'Sobrenome duvidoso: pode ser o Massimiliano Gambari registrado em Juiz de Fora (hipótese)'}
for i in 'giuseppina-ce filomena-ce giuseppe-ce luigi-ce amalia-ce pietro-ce'.split(): MAIS[i]='Deve ser da geração dos netos de Celeste Gambaro. O livro escreve “Sobr.” e não diz quem são os pais'
PROVA={3:'comprovado por documento',2:'provável',1:'hipótese',0:'informado pela família'}
def data(x):
    t=(x or {}).get('txt') or ''
    if not t: return ''
    m=re.match(r'antes de (\w+) de (\d{4})',t)
    if m and m[1] in MES: return f'BEF {MES[m[1]]} {m[2]}'
    m=re.match(r'(\d+)º? de (\w+) de (\d{4})',t)
    if m and m[2] in MES: return f'{int(m[1])} {MES[m[2]]} {m[3]}'
    m=re.match(r'(\w+) de (\d{4})',t)
    if m and m[1] in MES: return f'{MES[m[1]]} {m[2]}'
    return ('' if re.fullmatch(r'\d{4}',t) else 'ABT ')+str(x['ano'])
def nome(p):
    n=p['nome'].split(',')[0].strip(); w=n.split()
    return n if len(w)<2 or n=='Gio Batta' else ' '.join(w[:-1])+f' /{w[-1]}/'
def linha(n,tag,v=''):
    # o formato limita a linha a 255 letras: o resto continua em CONC, e quebra de parágrafo em CONT
    out=[]
    for k,par in enumerate(str(v).split('\n')):
        ped=[par[i:i+200] for i in range(0,len(par),200)] or ['']
        # CONC não pode começar nem terminar em espaço: passa a letra vizinha para a linha seguinte
        for j in range(len(ped)-1):
            while ped[j] and (ped[j][-1]==' ' or ped[j+1][:1]==' '): ped[j+1]=ped[j][-1]+ped[j+1]; ped[j]=ped[j][:-1]
        out.append((f'{n} {tag} {ped[0]}' if k==0 else f'{n+1} CONT {ped[0]}').rstrip()); out+=[f'{n+1} CONC {x}' for x in ped[1:]]
    return out
def escreve(B,destino):
    P={p['id']:p for p in B.PESSOAS}; D={d['id']:d for d in B.DOCS}
    idx={i:f'I{n+1}' for n,i in enumerate(P)}; sdx={i:f'S{n+1}' for n,i in enumerate(D)}; fam={}
    for p in B.PESSOAS:
        if p.get('eloPais')!=1 and (p.get('pai') or p.get('mae')): fam.setdefault((p.get('pai'),p.get('mae')),[]).append(p['id'])
        for c in p.get('conj') or []:
            fam.setdefault((p['id'],c) if p.get('sexo')=='m' else (c,p['id']),[])
    for f in fam.values(): f.sort(key=lambda i:((P[i].get('n') or {}).get('ano') or 9999,(P[i].get('n') or {}).get('txt') or ''))
    fdx={k:f'F{n+1}' for n,k in enumerate(fam)}
    def acha(i,verbo): return next((e for e in P[i].get('eventos',[]) if re.match(verbo,e['oque'])),None)
    def fonte(n,doc):
        o=linha(n,'SOUR',f'@{sdx[doc]}@')
        if doc in CITA: o+=linha(n+1,'QUAY',CITA[doc][0])+linha(n+1,'NOTE',CITA[doc][1])
        return o
    o=['0 HEAD','1 SOUR GAMBARO','2 NAME Acervo da família Gambaro','1 SUBM @U1@','1 GEDC','2 VERS 5.5.1','2 FORM LINEAGE-LINKED','1 CHAR UTF-8','1 LANG Portuguese','0 @U1@ SUBM','1 NAME Acervo da família Gambaro']
    for i,p in P.items():
        o.append(f'0 @{idx[i]}@ INDI')
        for k,n in enumerate(NOMES.get(i) or [nome(p)]): o+=linha(1,'NAME',n)+(['2 TYPE married'] if k else [])
        o.append(f"1 SEX {'F' if p.get('sexo')=='f' else 'M'}")
        if not p.get('vivo'):
            for tag,k,v in(('BIRT','n',r'Nasce( em|\.|$)'),('DEAT','m','Morre')):
                if not data(p.get(k)): continue
                o+=[f'1 {tag}',f'2 DATE {data(p[k])}']; e=acha(i,v)
                if e:
                    onde=ONDE.get((i,tag)) or PLAC.get(e.get('lugar'))
                    if onde: o.append('2 PLAC '+onde)
                    if e.get('doc'): o+=fonte(2,e['doc'])
            for d in B.DOCS:
                if i in d.get('gente',[]): o+=fonte(1,d['id'])
            o+=linha(1,'NOTE',NOTA.get(i) or 'Grau de prova: '+PROVA[p['nivel']])
            if i in MAIS: o+=linha(1,'NOTE',MAIS[i])
        if p.get('eloPais')==1: o+=linha(1,'NOTE','Pais possíveis, hipótese ainda sem documento: '+' e '.join(P[p[k]]['nome'].split(',')[0] for k in('pai','mae') if p.get(k)))
        if p.get('eloPais')==2: o+=linha(1,'NOTE','Vínculo com os pais: provável')
        o+=[f'1 FAMC @{fdx[k]}@' for k,f in fam.items() if i in f]+[f'1 FAMS @{fdx[k]}@' for k in fam if i in k]
    for (h,w),f in fam.items():
        o.append(f'0 @{fdx[(h,w)]}@ FAM')
        if h: o.append(f'1 HUSB @{idx[h]}@')
        if w: o.append(f'1 WIFE @{idx[w]}@')
        o+=[f'1 CHIL @{idx[c]}@' for c in f]
        e=next((x for a,b in((h,w),(w,h)) if a and b for x in P[a].get('eventos',[]) if re.match('Casa ',x['oque']) and P[b]['nome'].split()[0] in x['oque']),None)
        if e and not any(P[x].get('vivo') for x in(h,w) if x):
            o+=['1 MARR',f'2 DATE {data(e)}']+(['2 PLAC '+PLAC[e['lugar']]] if e.get('lugar') in PLAC else [])+(fonte(2,e['doc']) if e.get('doc') else [])
        if any(x and P[x]['nivel']==1 for x in(h,w)): o+=linha(1,'NOTE','Casal em hipótese: só consta em árvore on-line, sem documento')
    for i,d in D.items(): o+=[f'0 @{sdx[i]}@ SOUR']+linha(1,'TITL',d['titulo'])+linha(1,'PUBL',f"{d['arquivo']}. {d.get('ref','')}".strip())+(linha(1,'NOTE',d['url']) if d.get('url') else [])
    o.append('0 TRLR'); open(destino,'w',encoding='utf-8').write('\n'.join(o)+'\n')
    confere(o); return len(fam)
def confere(o):
    rec={}; at=None
    for l in o:
        assert len(l.encode())<=255,l
        m=re.match(r'0 @(\w+)@ (\w+)$',l)
        if m: at=m[1]; assert at not in rec; rec[at]=(m[2],[])
        elif l[0]!='0': rec.setdefault(at,('HEAD',[]))[1].append(l)
    for i,(t,ls) in rec.items():
        for l in ls:
            for a in re.findall(r'@(\w+)@',l): assert a in rec,(i,l)
        if t=='INDI':
            for l in ls:
                m=re.match(r'1 (FAMC|FAMS) @(\w+)@',l)
                if m: assert any(re.match(rf"1 {'CHIL' if m[1]=='FAMC' else '(HUSB|WIFE)'} @{i}@",x) for x in rec[m[2]][1]),(i,l)
        if t=='FAM':
            for l in ls:
                m=re.match(r'1 (HUSB|WIFE|CHIL) @(\w+)@',l)
                if m: assert any(re.match(rf"1 {'FAMC' if m[1]=='CHIL' else 'FAMS'} @{i}@",x) for x in rec[m[2]][1]),(i,l)
