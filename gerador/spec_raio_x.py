SLUG="raio-x-saude-da-mulher"
TITULO="Raio-X Saúde da Mulher"
H1="Raio-X <em>Saúde da Mulher</em>"
INTRO="<p>Seja muito bem-vinda! Este questionário deixa a nossa consulta ainda mais personalizada: quanto mais detalhes você compartilhar, mais o seu plano vai ser a sua cara.</p>"
AGRADECE="nome"
FREQ=["Mais de 1 vez ao dia","3 a 4 vezes na semana","1 a 3 vezes na semana","Raramente (mensal ou menos)"]
# tipos: t=texto curto, a=texto longo, d=data, r=escolha única, m=múltipla, e=escala
S=[
("Sobre você",None,[
 ("nome","t","Nome completo",1,{"ac":"name"}),
 ("nasc","d","Data de nascimento",1),
 ("altura","t","Altura",1,{"ph":"Ex.: 1,65 m"}),
 ("peso","t","Peso atual (se souber)",0,{"ph":"Ex.: 68 kg"}),
 ("peso_desejado","t","Peso desejado",1),
 ("profissao","t","Qual a sua profissão?",1),
 ("cidade","t","Em que cidade e estado você mora?",1),
 ("whatsapp","t","Qual o seu WhatsApp?",1,{"ac":"tel","ph":"(61) 99999-9999"}),
 ("email","t","Qual o seu melhor e-mail?",1,{"ac":"email"}),
]),
("O motivo da consulta",None,[
 ("motivo","a","Qual o principal motivo da consulta?",1,{"ajuda":"Ex.: endometriose, miomas, SOP, TPM, emagrecimento, fertilidade, gestação, menopausa, baixa imunidade, inflamação."}),
 ("saude","m","Você tem ou teve algum destes problemas de saúde?",1,{"op":["Diabetes","Problemas de pressão","Colesterol ou triglicérides altos","Problemas de coração","Câncer","Anemia","Problemas respiratórios","Nenhum desses"]}),
 ("outras_doencas","a","Tem ou já teve outra doença que não está na lista acima?",1,{"ajuda":"Psicossomáticas, gastrointestinais, hormonais…"}),
 ("cirurgias","a","Já fez alguma cirurgia? Se sim, qual ou quais?",1),
]),
("Sintomas e diagnósticos",None,[
 ("incomoda","m","O que mais te incomoda hoje?",1,{"op":["Cólica intensa","Dor pélvica","Dor durante a relação","Inchaço abdominal","Intestino preso","Diarreia","Gases","Cansaço","Baixa imunidade","Acne","Dificuldade para emagrecer","Queda de cabelo","Ansiedade","Insônia","Falta de libido","TPM","Fluxo menstrual intenso","Outro"]}),
 ("diagnosticos","m","Quais diagnósticos já foram confirmados por um médico?",1,{"op":["Endometriose","Adenomiose","Mioma","SOMP (antiga SOP)","Resistência à insulina","Hipotireoidismo","Hashimoto","Doença celíaca","Intestino irritável","Nenhum"]}),
]),
("Ciclo menstrual e fertilidade",None,[
 ("menarca","t","Com que idade você menstruou pela primeira vez?",1),
 ("ciclo","r","Seu ciclo é:",1,{"op":["Regular","Irregular","Não menstruo (menopausa, DIU, outro)"]}),
 ("fluxo","r","Como costuma ser o seu fluxo?",1,{"op":["Muito intenso","Intenso","Moderado","Pouco"]}),
 ("coagulos","r","Tem coágulos?",1,{"op":["Sim","Não"]}),
 ("colica","r","A cólica atrapalha as suas atividades?",1,{"op":["Nunca","Às vezes","Com frequência","Sempre"]}),
 ("engravidar","r","Está tentando engravidar?",1,{"op":["Sim","Não","Penso em engravidar no futuro"]}),
 ("gestacoes","t","Quantas gestações você já teve?",1),
 ("aborto","t","Teve algum aborto?",1),
]),
("Medicamentos e suplementos",None,[
 ("medicamentos","a","Quais medicamentos você usa?",1,{"ajuda":"Ex.: anticoncepcional, DIU, hormônios, análogos de GnRH, analgésicos, anti-inflamatórios, antidepressivos."}),
 ("suplementos","a","Quais suplementos você usa? Qual a dose de cada um?",1),
]),
("Rotina e bem-estar",None,[
 ("nota_alimentacao","e","Que nota você dá para a qualidade da sua alimentação?",1,{"de":0,"ate":10,"min":"péssima","max":"excelente"}),
 ("nota_sono","e","Que nota você dá para a qualidade do seu sono?",1,{"de":0,"ate":10,"min":"péssimo","max":"excelente"}),
 ("horarios_sono","t","Que horas costuma dormir e acordar?",1,{"ph":"Ex.: durmo 23h, acordo 6h30"}),
 ("mastigacao","e","Como você avalia a sua mastigação?",1,{"de":1,"ate":10,"min":"engulo quase sem mastigar","max":"mastigo até ficar pastoso"}),
 ("hidratacao","e","Como você avalia a sua hidratação?",1,{"de":1,"ate":10,"min":"bebo muito pouco","max":"excelente"}),
 ("agua","r","Quanta água você toma por dia?",1,{"op":["Menos de 1 litro","Entre 1 e 2 litros","2 litros ou mais","3 litros ou mais"]}),
 ("urina","r","Qual a cor da sua urina, na maior parte do dia?",1,{"op":["Transparente","Clara","Levemente escura","Muito escura"]}),
 ("evacua","r","Com que frequência você evacua?",1,{"op":["Todos os dias","Dia sim, dia não","Menos de 3 vezes na semana"]}),
 ("piora_intestino","a","Quais alimentos você percebe que pioram os sintomas intestinais?",1,{"ajuda":"Ex.: leite, queijo, glúten, feijão, cebola, alho, café, álcool."}),
 ("treino","a","Você treina? Se sim: quais modalidades, quantas vezes por semana e por quanto tempo?",1),
 ("pos_treino","m","Depois do treino você costuma sentir:",0,{"op":["Muito bem","Muito cansada","Dor excessiva","Fico resfriada ou gripada","Dor muscular que demora a passar"]}),
 ("estresse","e","Qual o seu nível de estresse?",1,{"de":0,"ate":10,"min":"nenhum","max":"muito alto"}),
]),
("Você e a comida",None,[
 ("relacao_comida","a","Como você descreveria a sua relação com a comida?",1),
 ("espera","a","O que você espera de mim como sua nutri?",1),
 ("outros_nutris","a","Já foi a outros nutricionistas? Quantas vezes? Do que mais gostou e do que não gostou?",1,{"ajuda":"Sem citar nomes."}),
 ("exames","r","Você tem exames feitos nos últimos 3 meses?",1,{"op":["Sim, vou te enviar","Não, pode solicitar"]}),
 ("horarios_fixos","a","Quais são os seus horários fixos na semana?",1,{"ajuda":"Aulas, treinos, cursos, trabalho…"}),
 ("refeicoes","t","Quantas refeições você faz por dia?",1),
 ("alergias","t","Tem alguma alergia ou intolerância alimentar?",1),
 ("alcool","t","Consome álcool, fuma ou usa outras substâncias?",1),
 ("ama","a","O que você ama comer?",1),
 ("aversao","a","Quais alimentos você não come de jeito nenhum?",1),
]),
("Com que frequência você come…",None,[
 ("f_gordura","r","Alimentos gordurosos e frituras",1,{"op":FREQ}),
 ("f_frutas","r","Frutas in natura",1,{"op":FREQ}),
 ("f_vegetais","r","Verduras e legumes",1,{"op":FREQ}),
 ("f_leite","r","Leite e derivados",1,{"op":FREQ}),
 ("f_doces","r","Doces e bebidas açucaradas",1,{"op":FREQ,"ajuda":"Refrigerante, suco, café ou chá com açúcar."}),
]),
("Suas preferências",None,[
 ("carnes","a","Você come todos os tipos de carne?",1),
 ("oleaginosas","a","Gosta de castanhas e oleaginosas (castanha-do-pará, amêndoas, amendoim, nozes, abacate, avelã, açaí, macadâmia, castanha de caju, baru)? Tem o hábito de comer?",1),
 ("raizes","a","Gosta de raízes como batata, batata-doce, mandioquinha, inhame, cará e mandioca? Tem o hábito de comer?",1),
]),
("Um dia na sua alimentação","Conte o que costuma comer em cada refeição: o quê, onde, em que horário e em que quantidade. Quanto mais detalhes, melhor.",[
 ("r_cafe","a","Café da manhã",1),
 ("r_almoco","a","Almoço",1),
 ("r_lanche","a","Lanche da tarde",1),
 ("r_jantar","a","Jantar ou lanche da noite",1),
]),
]
