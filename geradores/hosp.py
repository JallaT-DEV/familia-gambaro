# Hospedaria: documentos e transcrições, lidos nas páginas (linha a linha) e conferidos por um segundo leitor
from focos import CX,EXTRA
MI='Museu da Imigração do Estado de São Paulo'
LIC='Documento do Arquivo Público do Estado de São Paulo, digitalizado no acervo do Museu da Imigração. Uso não comercial, com citação da fonte.'
IDS={'salvatore':45179,'flamino':78117,'giobatta':102446,'celeste':150432,'guglielmo':288731,'lorenzo':289121,'camillo':290588,'candido':291124,'agambaro':328846,'giov':339859,'marciliano':409034,'vittorio':506127,'pietro':666733,'jose':718360,'raimondo13':1158694}
cxr=lambda b:[round(b[0],4),round(b[1],4),round(b[2]-b[0],4),round(b[3]-b[1],4)]
ANO='\n\nO ano vem do índice do museu; na página só há dia e mês.'
# k, título, ano, data, vapor, livro, página, família, resumo, linhas no livro, por extenso
T=[
('salvatore','Salvatore Gambaro e Rosario',1887,'23 de junho de 1887','','006','050','34910',
 'Dois trabalhadores italianos vindos do Rio, um de 29 anos, outro de 13. O livro não diz se eram parentes. Ficaram sem o auxílio do governo porque não formavam família.',
 '145  Salvatore – Gambaro   29\n146  Rosario   13\n(alto da página) Italiano, Trabalhador, Rio, Junho 23',
 'Salvatore Gambaro, 29 anos, e Rosario, 13 anos. Italianos, trabalhadores, vindos do Rio, entrada em 23 de junho.\n\nO navio está em branco na página; o índice do museu diz Béarn. O destino também é duvidoso: a linha parece dizer Capital, o índice diz Campinas. O livro escreve Gambaro. A dúvida vem de outro papel: a lista de um navio que chegou ao Rio na véspera traz dois “Gamarro” e nenhum Gambaro, ao lado de vários sobrenomes iguais aos desta página. O nome certo pode ser Gamarro, mas não está provado.\n\nA nota do fim da lista está na página seguinte, a 51, que não aparece aqui. Datada de 26 de junho de 1887, ela nega o auxílio a quem não constituía família e diz que eles não mostraram passaporte.'),
('flamino','Flamino Gambaro e família',1888,'8 de março de 1888','San Giorgio','009','107','00611',
 'Casal de agricultores com dois filhos pequenos e a mãe dele, Veronica, de 64 anos.',
 '78.025  Gambaro Flamino   Mar.do   29   C\n78.026  Giulia   Mulher   24\n78.027  Attilio   f.o   5   S\n78.028  Maria   "   2\n78.029  Veronica   Mãi   64   C',
 'Flamino (ou Flaminio) Gambaro, marido, 29 anos, casado. Giulia, mulher, 24. Attilio, filho, 5. Maria, filha, 2. Veronica, mãe, 64, casada. Agricultores vindos de Santos pelo vapor San Giorgio. Destino em branco.'+ANO),
('giobatta','Gio Batta Gambaro e as sete filhas',1888,'1º de junho de 1888','Fanfulla','011','226','02044',
 'Gio Batta (Giovanni Battista) e Maria chegam com sete filhas, de 18 a 2 anos. É uma das poucas famílias Gambaro com destino escrito: Valinhos, com Cândido Campos Novaes, provavelmente um fazendeiro. Pelo menos outras oito famílias do mesmo navio foram mandadas para ele.',
 'Immigrantes introdusidos pelo Governo Geral\n102.322  Gambaro Gio Batta   Mar.do   41   C\n102.323  Maria   Mulher   40\n102.324  Emilia   f.a   18   S\n102.325  Cesira   "   16\n102.326  Giuseppina   "   14\n102.327  Doralice   "   10\n102.328  Genoveffa   "   8\n102.329  Cesicana   "   5\n102.330  Giulietta   "   2\nDestino: Vallinhos, Cand.o Campos Novaes',
 'Gio Batta Gambaro, marido, 41 anos. Maria, mulher, 40. Filhas: Emilia, 18; Cesira, 16; Giuseppina, 14; Doralice, 10; Genoveffa, 8; Cesicana (assim no livro), 5; Giulietta, 2. Agricultores vindos de Santos pelo vapor Fanfulla. Destino: Valinhos, com Cândido Campos Novaes.\n\nO livro prova que a família foi mandada para lá, não que tenha chegado nem ficado.'+ANO),
('celeste','Celeste Gambaro e a família, doze pessoas',1888,'23 de dezembro de 1888','Fortunata R.','016','212','01361',
 'Doze pessoas: Celeste e Teresa, dois filhos, duas noras e seis crianças.',
 '150.461  Gambaro Celeste   Mar.do   61   C\n150.462  Teresa   Mulher   62\n150.463  Giovanni   f.o   35\n150.464  Rosa   Nora   35\n150.465  Antonio   f.o   27\n150.466  Filomena   Nora   21\n150.467  Giuseppina   Sobr.   9   S\n150.468  Filomena   "   6\n150.469  Luigi   "   4\n150.470  Amalia   "   3\n150.471  Pietro   "   0\n150.472  Giuseppe   "   5',
 'Celeste Gambaro, marido, 61 anos. Teresa, mulher, 62. Giovanni, filho, 35, e a nora Rosa, 35. Antonio, filho, 27, e a nora Filomena, 21. Crianças: Giuseppina, 9; Filomena, 6; Luigi, 4; Amalia, 3; Pietro, menos de 1 ano; Giuseppe, 5.\n\nO escrivão escreveu “Sobr.”, sobrinhos, ao lado das crianças. Pela posição na lista, devem ser netos de Celeste; o livro não diz de qual casal é cada um.'+ANO),
('guglielmo','Guglielmo Gambaro, 17 anos, só',1891,'27 de maio de 1891','Manilla','026','018','00240',
 'Um rapaz de 17 anos que entrou sozinho. Lorenzo Gambaro chegou no mesmo dia e no mesmo vapor, mas nada no livro liga os dois.',
 'Gambaro Guglielmo   17   só',
 'Guglielmo Gambaro, 17 anos, sozinho. Italiano, vindo de Santos pelo vapor Manilla. Destino em branco.'+ANO),
('lorenzo','Lorenzo Gambaro e família',1891,'27 de maio de 1891','Manilla','026','027','00364',
 'Lorenzo e Teresa chegam com quatro filhos. Dois meninos aparecem com o mesmo nome, Emilio.',
 'Gambaro Lorenzo   M.o   36\nTeresa   M.r   40\nRosa   f.   15\nEmilio   "   12\nAlbina   "   7\nEmilio   "   3',
 'Lorenzo Gambaro, marido, 36 anos. Teresa, mulher, 40. Filhos: Rosa, 15; Emilio, 12; Albina, 7; Emilio, 3 (o nome está repetido no livro). Italianos, vindos de Santos pelo vapor Manilla. Destino em branco.'+ANO),
('camillo','Camillo Gambaron, sobrenome parecido',1891,'31 de maio de 1891','Bourgogne','026','060','01021',
 'O livro escreve Gambaron, com o n final bem nítido. A página não diz se é uma variante de Gambaro ou outro sobrenome. Ela está aqui para ninguém confundir as famílias.',
 'Gambaron Camillo   M.o   31\nAdelaide   M.r   25\nElisa   f.   5\nLuigi   "   3\nVandia   "   1',
 'Camillo Gambaron, marido, 31 anos. Adelaide, mulher, 25. Filhos: Elisa, 5; Luigi, 3; Vandia, 1. Italianos, vindos de Santos pelo vapor Bourgogne.'+ANO),
('candido','Candido Gambaro e família',1891,'9 de junho de 1891','Città di Napoli','026','073','01211',
 'Candido e Clementina abrem a página do livro com três filhos. Quase com certeza são os primeiros da família de Noale a entrar em São Paulo, quatro meses antes de Giovanni e Regina.',
 'Gambaro Candido   M.o   32   Italiano   Santos   C. di Napoli   Junho 9   Observações: Governo Geral\nClementina   M.r   35\nEmilio   f.   8\nGiuseppe   "   7\nMaria   "   4',
 'Candido Gambaro, marido, 32 anos. Clementina, mulher, 35. Filhos: Emilio, 8; Giuseppe, 7; Maria, 4. Italianos, vindos de Santos pelo vapor Città di Napoli. Destino em branco.'+ANO),
('agambaro','Antonio Agambaro, grafia parecida',1891,'17 de setembro de 1891','Matteo Bruzzo','029','035','00743',
 'O livro escreve Agambaro. Pode ser erro do escrivão ou outro sobrenome; nada mais apareceu sobre a família.',
 'Agambaro Ant.o   m.o   35\nLucia   m.r   40\nGius.e   f.o   15',
 'Antonio Agambaro, marido, 35 anos. Lucia, mulher, 40. Giuseppe, filho, 15. Italianos, vindos de Santos pelo vapor Matteo Bruzzo. Destino provisório: a capital, São Paulo.'+ANO),
('giov','Giovanni, Regina e mais oito',1891,'20 de outubro de 1891','Vincenzo Florio','029','287','04933',
 'Giovanni e Regina entram em São Paulo com quatro filhos, uma nora e três netos. No dia anterior tinham saído da hospedaria de Juiz de Fora. O destino ficou em branco.',
 'Gambaro Giov.   m.o   61\nRegina   m.r   52\nGerolamo   f.o   28\nGiac.na   nora   24\nErnesto   netto   3\nMaria   "   2\nColombo   "   1\nRaimondo   f.o   24\nCarolina   "   18\nTeresa   "   16\nV.zo Florio [Rio e 8bro 20 estão escritos mais acima na página e valem também para esta família]',
 'Giovanni Gambaro, marido, 61 anos. Regina, mulher, 52. Gerolamo, filho, 28, a nora Giacoma, 24, e os netos Ernesto, 3, Maria, 2, e Colombo, 1. Mais três filhos: Raimondo, 24; Carolina, 18; Teresa, 16. Italianos. O livro dá o Rio como procedência e o Vincenzo Florio como navio. Entraram na Hospedaria em 20 de outubro. No Brasil já estavam pelo menos desde 25 de setembro, como mostra o livro de Juiz de Fora.\n\n“8bro” é abreviação de outubro.'+ANO),
('marciliano','Marciliano Gambaro',1892,'30 de março de 1892','Rio de Janeiro','033','229','02460',
 'Um homem de 37 anos que entrou sozinho. Dias antes, a hospedaria de Juiz de Fora registrou um Massimiliano Gambari, também de 37 anos e sozinho, a caminho de São Paulo. Pode ser o mesmo, e então o sobrenome dele não seria Gambaro. Contra isso, o livro de Juiz de Fora dá a Gambari outro vapor, o Rosario, e a saída em 6 de abril, depois desta entrada em São Paulo.',
 'Gambaro Marciliano   37   só',
 'Marciliano Gambaro, 37 anos, sozinho. Italiano, vindo do Rio pelo vapor Rio de Janeiro. Destino em branco.'+ANO),
('vittorio','Vittorio Gambaro e família',1893,'15 e 16 de junho de 1893','Matteo Bruzzo','041','069','37850',
 'Vittorio e Regina chegam com três filhos e a mãe dele, Teresa, de 67 anos, trazidos pela Sociedade Promotora de Imigração.',
 'Gambaro Vittorio   C.f.   32\nRegina   M.   31\nMarietta   F.   6\nGeremia   "   3\nDante   "   1\nTeresa   Mãe   67',
 'Vittorio Gambaro, chefe de família, 32 anos. Regina, mulher, 31. Filhos: Marietta, 6; Geremia, 3; Dante, 1. Teresa, mãe, 67. Italianos, vindos de Santos pelo vapor Matteo Bruzzo. Destino em branco.'+ANO),
('pietro','Pietro e Annunziata Gambaro',1896,'2 de janeiro de 1896','San Gottardo','052','094','41340',
 'Um casal jovem de agricultores. Nenhum filho aparece com eles na lista. No livro da Hospedaria, o destino ficou em branco.',
 'Gambaro Pietro   Chefe   M   26   Casado\nAnnunziata   Mulher   F   23   "',
 'Pietro Gambaro, chefe, 26 anos, casado. Annunziata, mulher, 23 anos: o segundo algarismo deixa dúvida neste livro, mas a lista do navio confirma. Católicos, agricultores, vindos de Santos pelo vapor San Gottardo.'),
('jose','José Gambaro, da Espanha',1896,'19 de agosto de 1896','Satellite','054','126','43300',
 'Família espanhola. A letra permite ler Gambaro, Gambero ou Gamboro, e nada a liga às famílias italianas.',
 'José Gambaro   Chefe   45   M   Cas\nConceição   M.er   32   F\nDolores   Filha   12   F   Solt.o\nJosé   10   M\nRaphael   7   M\nConceição   5   F\nJoaquina   2   M\nCath., Hespanha, Agri.',
 'José Gambaro (ou Gambero), chefe, 45 anos, casado. Conceição, mulher, 32. Dolores, filha, 12. Sem parentesco escrito: José, 10; Raphael, 7; Conceição, 5; Joaquina, 2. Católicos, espanhóis, agricultores.'),
('raimondo13','Raimondo Gambaro volta ao Brasil',1913,'20 de julho de 1913','Indiana','087','195','78080',
 'Raimondo, 45 anos, chega com a mulher e três filhos. Declara que já tinha vivido seis anos em Eleutério e que morava havia 17 em Pádua. Vai para a lavoura de café, de novo em Eleutério.',
 'Gambaro Raimondo   45   Chefe\nEugenia   41   Mulher\nAnna   5   Filhos\nMaria   3   "\nLuigi   2   "\nUltima residencia: Padova, Italia, 17 annos\nPorto de embarque: Genova   Vapor: Indiana   Entrada: 20-7-913\nJá esteve no Brazil: Eleuterio, 6 annos\nEstação: Eleuterio',
 'Raimondo Gambaro, chefe, 45 anos, e Eugenia, mulher, 41. Os dois sabem ler e escrever. Filhos: Anna, 5; Maria, 3; Luigi, 2. Católicos, agricultores. Última residência: Pádua, Itália, por 17 anos. Embarque em Gênova no vapor Indiana, desembarque em Santos, entrada em 20 de julho de 1913. Já esteve no Brasil: em Eleutério, por 6 anos. Destino: estação Eleutério, lavoura de café.\n\nO município ficou em branco. A estação com esse nome é a de Itapira, na divisa com Minas.\n\nO “Eleuterio, 6 annos” se repete, por aspas, nas linhas de Eugenia e das crianças, que tinham 5, 3 e 2 anos. Para as crianças não pode ser verdade. Por isso o dado só vale com segurança para Raimondo.'),
]
# quem entrou sozinho, ou sem formar família, não é “a família no livro”
ROT={'guglielmo':'Guglielmo no livro','marciliano':'Marciliano no livro','salvatore':'Os dois homens no livro','pietro':'O casal no livro'}
DOCS=[]
for k,t,a,data,v,l,p,f,res,orig,ext in T:
    n,b=CX[k]
    DOCS.append(dict(id='h-'+k,titulo=t,tipo='Livro da Hospedaria de Imigrantes',data=data,ano=a,img=f'hospedaria-{l}-{p}.jpg',rec=k+'.jpg',arquivo=MI,
      ref=f'Livro {int(l)}, página {int(p)}, família {f}'+(f', vapor {v}' if v else ''),url=f'https://www.museudaimigracao.org.br/acervo/registro-de-matricula/detalhes?id={IDS[k]}&livro={l}&pagina={p}&familia={f}',
      resumo=res,licenca=LIC,lugar='sp',nivel=None if k in('camillo','agambaro') else 2 if k=='jose' else 3,ctx=k in('camillo','agambaro'),gente=[],texto={'Como está no livro':orig,'Por extenso':ext},
      focos=[dict(nome=ROT.get(k,'A família no livro'),cx=cxr(b))]+[dict(nome=x,cx=cxr(y)) for x,y in EXTRA.get(k,[])]))
