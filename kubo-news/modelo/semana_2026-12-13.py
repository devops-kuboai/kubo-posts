from kubonews import *
import os
o='saida/';os.makedirs(o,exist_ok=True)
P={
'pix':('Pix bate recorde','em um único dia','330,5 milhões de transações em 4 de dezembro, segundo o Banco Central',
 ('O QUE ACONTECEU','Um novo recorde do Pix',['O Pix registrou 330,5 milhões de transações em 4 de dezembro de 2026','O sistema movimentou R$ 188,2 bilhões e superou a marca de novembro','Na média do dia, foram cerca de 3.825 transações por segundo']),
 ('POR QUE ISSO INSPIRA','Tecnologia brasileira que virou rotina',['Criado pelo Banco Central, o Pix virou o jeito preferido de pagar no país','Para 2027, o BC prevê melhorias no Pix Automático e mais segurança','O Brasil é referência mundial em pagamentos instantâneos']),
 'Banco Central, via IstoÉ (07/12/2026)'),
'startups':('Startups de IA do Brasil','batem recorde','Elas captaram US$ 449 milhões em 2026, 58% a mais que em todo o ano de 2025',
 ('O QUE ACONTECEU','Mais dinheiro para inovar',['O relatório da gestora Headline, com apoio da AWS, mapeou 475 startups brasileiras de IA','Até 26 de agosto, elas captaram US$ 449 milhões, contra US$ 285 milhões em todo o ano passado','94% do dinheiro foi para empresas com a IA no centro do produto']),
 ('POR QUE ISSO INSPIRA','O Brasil no mapa da IA',['Investidores estão apostando em soluções criadas aqui','Mais capital significa mais produtos, empregos e inovação','O ecossistema brasileiro de IA está ganhando força']),
 "Brazil's AI Ecosystem Report 2026 (Headline e AWS), via wproo (03/12/2026)"),
'cora':('O Canva ganhou','um agente de IA','A Cora monta projetos inteiros a partir de um briefing, e tudo continua editável',
 ('O QUE ACONTECEU','Do briefing à campanha pronta',['A Cora é um agente de IA que trabalha dentro do editor do Canva','A partir de um briefing, cria apresentação, posts e materiais de campanha','Ela pode usar as diretrizes da sua marca e informações de apps conectados']),
 ('POR QUE ISSO INSPIRA','Criar ficou mais fácil',['A novidade chega também a quem usa o Canva gratuito, no mundo todo','O resultado continua editável: a IA começa e você finaliza','Pequenos negócios ganham uma ajuda e tanto no marketing']),
 'The Neuron: "Everything That Happened in AI Today" (09/12/2026)'),
'buscados':('O que o Brasil','mais buscou em 2026','Minecraft, passagens aéreas e PlayStation 5 lideram os produtos mais buscados no Google',
 ('O QUE ACONTECEU','O ranking do ano',['O Google divulgou em 2 de dezembro os 100 produtos mais buscados de 2026','No topo: Minecraft, passagens aéreas, PlayStation 5, iPhone 17 e iPhone 16','Em ano de Copa, álbuns, figurinhas e camisas da Seleção também apareceram']),
 ('O QUE ISSO MOSTRA','Os desejos dos brasileiros',['Games, viagens e tecnologia dominaram o interesse das pessoas','Grandes eventos, como a Copa, mudam o que o país procura','Para quem vende, estar presente nas buscas faz toda a diferença']),
 'Google Brasil, "Os 100 mais buscados do Google em 2026" (02/12/2026)'),
'radiologia':('Médicos e IA','juntos são melhores','Com ajuda da IA, radiologistas foram mais precisos e revisaram exames mais rápido',
 ('O QUE ACONTECEU','Um estudo com tumores cerebrais',['Pesquisadores da University College London testaram IA com 11 radiologistas','Eles analisaram 564 ressonâncias magnéticas de tumores cerebrais','Com a IA, 8 dos 11 médicos ficaram mais precisos, e o tempo de revisão caiu cerca de um terço']),
 ('POR QUE ISSO INSPIRA','Um time que aprende junto',['A IA também melhorou com as contribuições dos médicos','Os dois ficaram melhores em perceber quando podiam estar errados','A decisão segue com o médico, agora com um apoio a mais']),
 'University College London, via Medical Xpress e The Neuron (11/12/2026)'),
'agro':('Robôs autônomos','ganham espaço no campo','A Burro já vendeu 830 veículos agrícolas autônomos e vende de 25 a 30 por mês',
 ('O QUE ACONTECEU','A tecnologia chegou à lavoura',['A empresa americana Burro fabrica veículos agrícolas que trabalham de forma autônoma','Já são 830 unidades vendidas, com mais 25 a 30 novas por mês','Ela captou mais US$ 30 milhões e abre uma fábrica na Pensilvânia em janeiro de 2027']),
 ('POR QUE ISSO INSPIRA','Mais apoio para quem produz',['Robôs assumem tarefas repetitivas e pesadas no dia a dia do campo','As equipes podem focar no que exige experiência e decisão','A tecnologia ajuda o agro a produzir mais com menos esforço']),
 'The Neuron: "Everything That Happened in AI Today" (09/12/2026)'),
'crit42':('De Brasília','para 68 países','A startup Crit42 lançou três jogos em 2026 e já tem jogadores pelo mundo',
 ('O QUE ACONTECEU','Games feitos no Brasil',['A Crit42, de Brasília, lançou três jogos na Steam em 2026 e já soma oito títulos comerciais','Os jogos já chegaram a consumidores de 68 países, com a maior parte das vendas no exterior','O tempo de produção caiu de cerca de três anos para quatro a oito meses']),
 ('POR QUE ISSO INSPIRA','Talento brasileiro no mundo',['A startup recebeu R$ 110 mil da Fundação de Apoio à Pesquisa do DF','Ela também criou o Tale to Game, um software com IA para gerir projetos de jogos','Para 2027, prepara cinco novos títulos e uma expansão']),
 'PD News: "Startup do Distrito Federal transforma protótipos em jogos" (12/12/2026)'),
'reflorestamento':('IA ajuda a','acompanhar o reflorestamento','No Quênia, novos dados fizeram a IA encontrar três vezes mais árvores nas imagens',
 ('O QUE ACONTECEU','Contando árvores com IA',['O projeto Miti360 mapeou 770 hectares da Floresta Kieni, no Quênia','A base reúne 61.866 árvores marcadas e 1.208 árvores medidas uma a uma','Com esses dados, a detecção do modelo DeepForest subiu de 24% para 77,9%']),
 ('POR QUE ISSO INSPIRA','Tecnologia a favor da natureza',['Medir o crescimento das florestas fica mais rápido e barato','Projetos de reflorestamento podem mostrar resultados com mais precisão','A IA ajuda a cuidar do planeta, árvore por árvore']),
 'The Neuron: "Everything That Happened in AI Today" (11/12/2026)'),
}
if __name__=='__main__':
    names=list(P)
    for nm,(t1,t2,sub,b1,b2,src) in P.items():
        cover(f'px/{nm}.jpg',t1,t2,sub,o+nm+'_1.jpg')
        body(*b1,o+nm+'_2.jpg',1);body(*b2,o+nm+'_3.jpg',2)
        last(src,o+nm+'_4.jpg')
    m=Image.new('RGB',(2160,675*len(names)))
    for j,nm in enumerate(names):
        for k in range(4): m.paste(Image.open(f'{o}{nm}_{k+1}.jpg').resize((540,675)),(k*540,j*675))
    m.resize((1440,450*len(names))).save('/home/claude/prev_1320.jpg',quality=85)
