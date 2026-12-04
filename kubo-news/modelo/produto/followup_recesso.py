"""Follow Up Solution, dezembro: fechar o ano com as entregas dos fornecedores no prazo, antes do recesso."""
import sys,os
AQUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQUI)
_src=open(os.path.join(AQUI,'followup_tablet.py')).read();exec(_src[:_src.rindex("if __name__")])
AMB=(255,176,0)
LIN=[('Usinagem de eixos',0.90,'90%',CY,'Entrega prevista: 18/12  ·  5 fotos'),
     ('Caldeiraria',0.55,'Em risco',AMB,'Recesso em 19/12  ·  alerta enviado'),
     ('Montagem elétrica',1.0,'Concluído',GRN,'Entregue no prazo  ·  6 fotos')]
if __name__=='__main__':
    PX='/home/claude/fus_px';o='/home/claude/kubo-posts/saida/followup_recesso/';os.makedirs(o,exist_ok=True)
    F=[('Antes do recesso','Veja o que cada fornecedor entrega até a parada'),('Com evidências','Fotos e percentual de cada etapa'),('Sem surpresa','Alerta quando uma entrega entra em risco')]
    cx=float(sys.argv[1]) if len(sys.argv)>1 else 0.30
    tx=int(sys.argv[2]) if len(sys.argv)>2 else 330; ty=int(sys.argv[3]) if len(sys.argv)>3 else 640
    arte2(f'{PX}/32845690.jpg',cx,0.85,120,['Feche o ano com'],['entregas no prazo'],F,o+'recesso.jpg',(570,250),(tx,ty),pw=440)
