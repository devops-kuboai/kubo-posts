from kubonews import *
import os
o='saida/';os.makedirs(o,exist_ok=True)
P={
'produtividade':('Onde a IA chegou,','a produtividade cresceu mais','Nos setores mais expostos à IA, a produtividade acelerou 6 pontos a mais, aponta relatório',
 ('O QUE ACONTECEU','Um novo retrato da economia',['O Economic Index de dezembro da Anthropic comparou setores da economia dos EUA','Nos setores mais expostos à IA, o crescimento anual da produtividade acelerou cerca de 6 pontos percentuais a mais','Os pesquisadores lembram que a IA provavelmente não explica toda a diferença']),
 ('POR QUE ISSO INSPIRA','Fazer mais com o mesmo tempo',['Até agora, o estudo não encontrou efeito geral claro sobre salários nem sobre desemprego','O sinal é de equipes ganhando tempo para o que importa','Quem aprende a usar a IA no dia a dia sai na frente']),
 'Anthropic Economic Index (dezembro de 2026), via The Neuron (16/12/2026)'),
'biometria':('Adeus, senha','nas compras do Google Play','A Play Store vai usar digital ou reconhecimento facial como padrão para confirmar compras',
 ('O QUE ACONTECEU','Mais praticidade na hora de comprar',['Nas próximas semanas, a biometria vira o método padrão para confirmar compras na Play Store, inclusive no Brasil','Ela substitui a senha da conta Google na hora de autorizar a compra','Vale para apps, jogos e compras dentro de aplicativos que usam o pagamento da loja']),
 ('POR QUE ISSO IMPORTA','Menos senhas, mais segurança',['Quem já escolheu outro método ou não tem biometria configurada continua como está','O Google também defende as passkeys, chaves de acesso que dispensam a senha','Dica: no celular da família, toda digital cadastrada pode autorizar compras']),
 'Canaltech: "Google Play Store vai adotar biometria como padrão para autorizar compras" (dezembro de 2026)'),
'vidareal':('A IA já faz parte','da rotina dos brasileiros','53% dos brasileiros usam IA algumas vezes por semana ou mais, revela pesquisa',
 ('O QUE ACONTECEU','A pesquisa IA na Vida Real',['A Talk, com apoio do inovabra, ouviu 2.400 pessoas na 3ª edição da pesquisa','53% dos brasileiros usam ferramentas com IA algumas vezes por semana ou mais','O uso no trabalho subiu de 43% para 56% dos usuários entre 2024 e 2026']),
 ('PARA QUE AS PESSOAS USAM','Tirar dúvidas e aprender',['Entre os usuários avançados, 73% usam a IA toda semana para tirar dúvidas','59% usam para estudar e aprender coisas novas','A palavra final ainda é humana: a IA virou conselheira, não chefe']),
 'Pesquisa IA na Vida Real (Talk e inovabra), via Forbes Brasil (dezembro de 2026)'),
'natal':('A tecnologia que','rastreia o Papai Noel','Há cerca de 70 anos, o NORAD acompanha o trenó, e hoje dá para seguir tudo pelo celular',
 ('COMO TUDO COMEÇOU','Um engano que virou tradição',['Em 1955, um anúncio de Natal divulgou por engano o telefone do NORAD como se fosse o do Papai Noel','Um oficial de plantão entrou na brincadeira e passou a localização do bom velhinho às crianças','Desde então, o comando aeroespacial dos EUA "rastreia" o trenó todo dia 24']),
 ('COMO ACOMPANHAR HOJE','Diversão para a família toda',['O NORAD usa radares e satélites na brincadeira e mostra a rota em site e aplicativos','O Google Santa Tracker tem jogos e mostra por onde o Papai Noel já passou','O Flightradar24 mostra o trenó como uma aeronave especial voando pelo mundo']),
 'NORAD Tracks Santa, via Times Brasil e Canaltech'),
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
    m.resize((1440,450*len(names))).save('/home/claude/prev_2124.jpg',quality=85)
