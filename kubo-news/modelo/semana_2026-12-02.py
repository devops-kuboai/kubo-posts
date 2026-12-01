from kubonews import *
import os
o='saida/';os.makedirs(o,exist_ok=True)
def foto(nm):
    p=f'px/{nm}.jpg'
    return p if os.path.exists(p) else Image.new('RGB',(1500,1000),(190,200,215))
P={
'reinvent':('AWS cria regras','para agentes de IA','No re:Invent, a Amazon apresentou o Greenlight: a empresa escreve as regras em linguagem simples e o agente segue',
 ('O QUE ACONTECEU','Regras claras para a IA trabalhar',['A AWS anunciou o Greenlight, em versão de testes, no maior evento de nuvem do mundo, em Las Vegas','A empresa escreve regras como "nunca movimentar dinheiro sem aprovação", e o sistema as transforma em regras exatas','As regras ficam fora do agente, que não consegue vê-las nem alterá-las: o que violar uma regra é bloqueado']),
 ('POR QUE ISSO INSPIRA','Confiança para delegar mais',['Com limites claros, as empresas podem confiar tarefas importantes aos agentes de IA','Delta Air Lines e LoanLogics planejam usar a novidade, e Salesforce e ServiceNow vão integrá-la','A AWS também anunciou um roteador que escolhe o modelo certo para cada tarefa e promete reduzir custos']),
 'tbreak: "AWS re:Invent 2026: Key announcements from Matt Garman\'s keynote" (01/12/2026)'),
'compras':('Quase metade quer','uma IA que compre por eles','43,9% dos brasileiros com smartphone querem um agente de IA que faça compras online',
 ('O QUE ACONTECEU','A IA chega ao carrinho de compras',['A pesquisa Panorama Mobile Time/Opinion Box perguntou sobre um agente que compra pela internet','Na proposta, a IA pesquisa e escolhe, mas a aprovação final continua com o usuário','O interesse chega a 49,5% nas classes A e B']),
 ('POR QUE ISSO IMPORTA','O jeito de comprar está mudando',['O consumidor quer ganhar tempo sem perder o controle da decisão','Lojas e marcas vão precisar ser encontradas e entendidas pelas IAs','A pergunta para quem vende: seu negócio está pronto para atender um agente de IA?']),
 'Panorama Mobile Time/Opinion Box, via my2cents.ai (24/11/2026)'),
'escolas':('IA chega às escolas','públicas do Brasil','Projeto de até US$ 10 milhões vai testar IA para apoiar professores e gestores',
 ('O QUE ACONTECEU','Uma aliança pela educação',['A Anthropic e a Aliança de IA para a Educação vão cofinanciar até US$ 10 milhões, cerca de R$ 59 milhões','A Aliança reúne a Fundação Lemann, a Telles Foundation e a VélezReyes+','Os primeiros pilotos começam em 2027, em escolas e instituições públicas']),
 ('POR QUE ISSO INSPIRA','Tecnologia a serviço de quem ensina',['O foco é gestão escolar, liderança pedagógica e o trabalho dos professores','Os dados dos alunos não serão usados para treinar os modelos de IA','Bons professores com boas ferramentas podem transformar milhares de salas de aula']),
 'Anúncio da Anthropic e da Aliança de IA para a Educação, via my2cents.ai (24/11/2026)'),
'museu':('Um museu onde','você conversa com as obras','O Museu das Favelas, em São Paulo, estreou um guia com agentes de IA',
 ('O QUE ACONTECEU','Cada obra com o seu próprio guia',['O Museu das Favelas é o primeiro do Brasil a usar a solução da francesa Ask Mona','O visitante escaneia um QR Code e faz perguntas, sem criar conta nem baixar aplicativo','Cada uma das dez obras da exposição tem um agente de IA treinado só sobre ela']),
 ('POR QUE ISSO INSPIRA','Arte mais perto das pessoas',['Quem visita pode tirar dúvidas no próprio ritmo, na hora em que a curiosidade aparece','A tecnologia ajuda a contar a história de cada obra para mais gente','A cultura também pode ganhar muito com a inteligência artificial']),
 'Museu das Favelas e Ask Mona, via my2cents.ai (24/11/2026)'),
'gastos':('Empresas brasileiras','dobraram o uso de IA','O gasto com ferramentas de IA cresceu 176% em oito meses, segundo levantamento da Pluggy',
 ('O QUE ACONTECEU','A IA entrou no orçamento',['O levantamento analisou dados anônimos de 225 mil empresas conectadas à Pluggy','Entre as que já pagam por IA, seis em cada dez aumentaram o investimento','Um terço também passou a usar mais ferramentas de IA do que antes']),
 ('POR QUE ISSO INSPIRA','A IA virou ferramenta do dia a dia',['A maioria começa pequena: 62,8% das empresas gastam menos de R$ 300 por mês','Testar com pouco e crescer com o resultado é o caminho de muitas empresas','Quem começa agora ainda chega cedo']),
 'TI Inside: "Empresas brasileiras mais que dobraram gastos com IA em 2026, aponta levantamento" (11/11/2026)'),
'eddie':('O primeiro alô','agora é de uma IA','A Ticket, da Edenred Brasil, lançou o Eddie, um agente de IA que atende o telefone',
 ('O QUE ACONTECEU','Atendimento mais rápido desde o início',['O Eddie atende a primeira etapa das ligações e entende o motivo do contato','Ele identifica quem está ligando: empresa, RH ou usuário do cartão','Quando precisa, passa a ligação para um atendente humano']),
 ('POR QUE ISSO INSPIRA','Menos espera, mais solução',['O cliente pula etapas desnecessárias e chega mais rápido a quem resolve','A equipe humana fica com as conversas que mais precisam dela','A tecnologia é do grupo GBI Brasil']),
 'Anúncio da Ticket (Edenred Brasil), via my2cents.ai (24/11/2026)'),
'lumi':('Uma IA brasileira','que fala português','A UFG lançou o Ceia Lumi, um modelo de linguagem feito para a realidade do Brasil',
 ('O QUE ACONTECEU','IA feita aqui, para o português',['O Ceia, centro de IA da Universidade Federal de Goiás e unidade Embrapii, lançou o Ceia Lumi','É um modelo de linguagem criado para o português e adaptado à realidade brasileira','Pesquisadores, desenvolvedores e empresas já podem baixá-lo gratuitamente no Hugging Face']),
 ('POR QUE ISSO INSPIRA','Mais autonomia para o Brasil',['Empresas podem usar o modelo como ponto de partida para criar suas próprias soluções','A proposta é impulsionar negócios e depender menos de tecnologia estrangeira','Ciência brasileira virando ferramenta para a indústria']),
 'Embrapii: "Inteligência Artificial brasileira para a indústria já é realidade" (09/11/2026)'),
'ifood':('A IA ficou','muito mais barata','No iFood, o custo por token caiu 86%, e a maioria já roda em modelos abertos',
 ('O QUE ACONTECEU','Mais IA, conta menor',['Segundo o CEO do iFood, Diego Barreto, oito em cada dez tokens já rodam em modelos open source','Na Zoop, do mesmo grupo, o uso de IA cresceu 30 vezes desde janeiro','O consumo de tokens subiu 106% desde junho, enquanto a conta caiu 51%']),
 ('POR QUE ISSO INSPIRA','IA ao alcance de mais empresas',['Com custos menores, dá para usar IA em mais tarefas do dia a dia','Modelos abertos dão mais opções para quem quer começar','O que era caro há pouco tempo já cabe no orçamento de empresas menores']),
 'Declarações de Diego Barreto, CEO do iFood, via my2cents.ai (24/11/2026)'),
'criadores':('9 em cada 10','criadores usam IA','89% dos criadores brasileiros já usam IA em imagens e vídeos, segundo o YouTube',
 ('O QUE ACONTECEU','A criatividade ganhou uma aliada',['O relatório "Criatividade Humana e IA", do YouTube, ouviu 644 brasileiros de 14 a 44 anos','Cerca de 89% dos criadores usam IA para produzir imagens e vídeos','Entre quem publicou vídeos no último ano, 73% querem usar IA para variar a forma de aparecer']),
 ('POR QUE ISSO INSPIRA','Ideias humanas, ferramentas novas',['81% se sentem inspirados a testar ferramentas depois de ver vídeos que as usam','A IA acelera a produção, e a ideia continua sendo de quem cria','Nunca foi tão fácil tirar um projeto criativo do papel']),
 'YouTube, relatório "Criatividade Humana e IA", via my2cents.ai (24/11/2026)'),
}
if __name__=='__main__':
    names=list(P)
    for nm,(t1,t2,sub,b1,b2,src) in P.items():
        cover(foto(nm),t1,t2,sub,o+nm+'_1.jpg')
        body(*b1,o+nm+'_2.jpg',1);body(*b2,o+nm+'_3.jpg',2)
        last(src,o+nm+'_4.jpg')
    m=Image.new('RGB',(2160,675*len(names)))
    for j,nm in enumerate(names):
        for k in range(4): m.paste(Image.open(f'{o}{nm}_{k+1}.jpg').resize((540,675)),(k*540,j*675))
    m.resize((1440,450*len(names))).save('prev_semana.jpg')
