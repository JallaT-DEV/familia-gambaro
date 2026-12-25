# prepara as imagens novas do acervo: copia páginas originais e junta recortes de jornal sem as legendas de trabalho
import sys,os
from PIL import Image
V,ORIG,OUT=sys.argv[1:4]; E=V+'/evidence/'
def salva(a,n,q=80,W=2300,H=2900):
    a=a.convert('RGB'); a.thumbnail((W,H),Image.LANCZOS); a.save(f'{OUT}/{n}.jpg',quality=q,optimize=True,progressive=True); print(n,a.size,os.path.getsize(f'{OUT}/{n}.jpg')//1024,'KB')
ab=lambda f:Image.open(f).convert('RGB')
def pilha(f,cx,gap=26,cor='white'):
    a=ab(f); ps=[a.crop((x0+3,y0+3,x1-3,y1-3)) for y0,y1,x0,x1 in cx]; w=max(p.width for p in ps); c=Image.new('RGB',(w+40,sum(p.height+gap for p in ps)+gap),cor); y=gap
    for p in ps: c.paste(p,(20,y)); y+=p.height+gap
    return c
S=lambda n:sys.argv[4:]==[] or n in sys.argv[4:]
SIMPLES={ # nome: origem
 'folha-padova-114':ORIG+'/foglio-giov-114.jpg','folha-padova-115':ORIG+'/foglio-giov-115.jpg','folha-padova-106':ORIG+'/foglio-candido-106.jpg','folha-padova-108':ORIG+'/foglio-candido-108.jpg',
 'juiz-de-fora-1891':ORIG+'/jf-sa862-76.jpg','gottardo-1895-capa':ORIG+'/gottardo-1.jpg','gottardo-1895-lista':ORIG+'/gottardo-19.jpg','boara-1891':ORIG+'/boara-8.jpg','hospedaria-004-098':ORIG+'/hospedaria-004-098.jpg',
 'obito-1881-padova':E+'veneto/obito-1881-luigi-gambaro-brentelle-padova.jpg',
 'moniego-1806-giacomo':E+'noale/moniego_nato_1806_giacomo_gambaro_n3.jpg','moniego-1807-giacomo':E+'noale/moniego_morto_1807_giacomo_gambaro_n17.jpg','moniego-1808-elisabetta':E+'noale/moniego_nato_1808_elisabetta_gambaro_n22.jpg',
 'moniego-1808-giovanni':E+'noale/moniego_morto_1808_n24_testemunha_giovanni_qm_santo_gambaro.jpg','scorze-1809-tomaso':E+'noale/scorze_nato_1809_tomaso_favero_mae_anna_gambaro_n41.jpg','moniego-1810-anna':E+'noale/moniego_nato_1810_anna_gambaro_n133.jpg',
 'moniego-1813-luigia':E+'noale/moniego_nato_1813_luigia_gambaro_n53.jpg','moniego-1813-angela':E+'noale/moniego_nato_1813_angela_gambaro_n82.jpg','noale-1814-giuseppe':E+'noale/noale_nato_1814_n91_testemunha_giuseppe_gambaro_salzano.jpg',
 'boerio-1829':E+'sobrenome/boerio-1829-p244-gambaro-veneziano.jpg','casaccia-1876':E+'sobrenome/casaccia-1876-p401-gambao-genoves.jpg','mattioli-1712':E+'sobrenome/mattioli-1712-p207-xilogravura-gambaro.jpg','genova-1144':E+'sobrenome/registro-curia-genova-1144-p248-libellus-gambari-molassana.jpg',
 'veneza-1301':E+'sobrenome/predelli-1876-p19-1301-andrea-gambaro-falegname-veneza.jpg','veneza-1451':E+'sobrenome/nuovo-archivio-veneto-16-p110-1451-antonius-gambaro-notarius-veneza.jpg','chioggia-1425':E+'sobrenome/archivio-veneto-24-p54-1425-1462-gambari-cidadaos-de-chioggia.jpg','rosara-1060':E+'sobrenome/gloria-1877-p212-1060-04-08-canpo-de-gambaro-rosara.jpg',
}
for n,f in SIMPLES.items():
    if S(n): salva(ab(f),n,W=2700 if n.startswith('folha') else 2100)
J=E+'jornais/'
P={
 'jornal-1887':(J+'oesp_1887-05-31_p02_sociedade_militi_italiani_antonio_gambaro.jpg',[(188,649,20,1480),(714,1428,20,1480),(1493,2181,20,1480),(2246,2855,20,1480)]),
 'jornal-1888':(E+'verificacao_brasil/oesp_1888-05-22_p02_matadouro_de_s_paulo_protesto_dos_marchantes_frederico_gambaro.jpg',[(190,969,18,1381),(1873,2678,18,1381),(4307,4985,18,1381),(5830,6605,18,1381)]),
 'jornal-1908':(J+'oesp_1908-03-01_p02_e_deutsche_zeitung_1908-03-06_p11_morte_vittorio_gambaro_companhia_de_gaz.jpg',[(2700,3098,20,1017),(3362,3928,20,1318),(296,832,20,1170),(2099,2577,20,1170)]),
 'livro-1924':(J+'gli_italiani_nel_brasile_1924_p122_ditta_simonini_gambaro_federico_gambaro.jpg',[(179,451,19,1479),(517,831,19,1218),(894,1706,19,1319)]),
 'jornal-1926':(J+'il_pasquino_coloniale_1926-04-03_un_lutto_francesco_gambaro_san_fili_cosenza.jpg',[(188,719,20,1120),(784,2589,20,1120)]),
 'jornal-1939':(J+'correio_paulistano_1939-02-19_p06_obito_federico_gambaro_san_fili_cosenza.jpg',[(108,1198,20,1480)]),
 'jornal-1946':(J+'oesp_1946-03-16_p02_obito_regina_viuva_vitorio_gambaro.jpg',[(178,1004,20,1480),(1069,1887,20,1480)]),
 'jornal-1953':(J+'oesp_1953-11-18_p07_obito_humberto_gambaro_piracicaba.jpg',[(154,748,20,1480)]),
}
for n,(f,cx) in P.items():
    if S(n): salva(pilha(f,cx),n,W=1500,H=5000)
if S('genova-1389'):
    a=ab(E+'sobrenome/liber-iurium-1389-07-13-illarius-gambarus-notarius-anziano-genova.jpg'); w=a.width
    ps=[a.crop((0,0,w,1010)),a.crop((0,2345,w,a.height))]; c=Image.new('RGB',(w,sum(p.height for p in ps)+30),'white'); y=0
    for p in ps: c.paste(p,(0,y)); y+=p.height+30
    salva(c,'genova-1389',W=1500)
if S('moniego-1807-casamento'):
    a,b=ab(E+'noale/moniego_matrimonio_1807_anna_gambaro_giovanni_favaro_n1_a.jpg'),ab(E+'noale/moniego_matrimonio_1807_anna_gambaro_giovanni_favaro_n1_b.jpg'); print('casamento',a.size,b.size)
