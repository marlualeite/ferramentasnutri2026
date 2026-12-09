SLUG="check-up-canetas-glp1"
TITULO="Check-up Canetas Emagrecedoras"
H1="Check-up <em>Canetas Emagrecedoras</em>"
TEMPO="10 minutos"
INTRO="<p>Bem-vindo(a)! Este questionário faz parte do seu Check-up Nutricional para quem usa canetas emagrecedoras (GLP-1/GIP). Ele me ajuda a conhecer sua saúde, alimentação, rotina e experiência com a medicação, para o seu acompanhamento ser seguro, saudável e do seu jeito.</p>"
AGRADECE="nome"
FREQ=["Nunca","1 a 2 vezes na semana","3 a 5 vezes na semana","Todos os dias"]
E10=lambda mi,ma:{"de":1,"ate":10,"min":mi,"max":ma}
S=[
("Sobre você",None,[
 ("nome","t","Nome completo",1,{"ac":"name"}),
 ("profissao","t","Profissão",1),
 ("altura","t","Altura",1,{"ph":"Ex.: 1,65 m"}),
 ("peso","t","Peso atual",1,{"ph":"Ex.: 82 kg"}),
 ("peso_max","t","Maior peso que já teve",1),
 ("peso_min","t","Menor peso na vida adulta",1),
 ("peso_desejado","t","Qual o seu peso desejado?",1),
]),
("A medicação",None,[
 ("medicacao","r","Qual medicação você usa?",1,{"op":["Mounjaro (tirzepatida)","Ozempic (semaglutida)","Wegovy (semaglutida)","Saxenda (liraglutida)","Lipoless (tirzepatida)","Tyrzec (tirzepatida)","Outra"]}),
 ("tempo_uso","r","Há quanto tempo usa?",1,{"op":["Menos de 1 mês","1 a 3 meses","3 a 6 meses","Mais de 6 meses"]}),
 ("dose","t","Qual a dose atual?",1,{"ph":"Ex.: 5 mg por semana"}),
 ("prescritor","r","Quem prescreveu?",1,{"op":["Endocrinologista","Clínico geral","Nutrólogo","Outro profissional","Uso por conta própria"]}),
 ("objetivo","m","Qual o seu principal objetivo?",1,{"op":["Emagrecer","Melhorar os exames","Reduzir gordura abdominal","Controlar o diabetes","Preparar para uma gravidez"]}),
 ("sintomas","m","Quais sintomas você teve com a medicação?",1,{"op":["Náusea","Vômito","Azia","Refluxo","Prisão de ventre","Diarreia","Gases","Estômago pesado","Arrotos frequentes","Dor abdominal","Dor de cabeça","Fraqueza","Tontura","Nenhum"]}),
 ("hipoglicemia","r","Já teve episódios de hipoglicemia?",1,{"op":["Sim","Não","Não sei"]}),
]),
("Sua alimentação hoje",None,[
 ("refeicoes","t","Quantas refeições você faz por dia?",1),
 ("proteina","r","Costuma comer proteína em todas as refeições?",1,{"op":["Sim","Na maioria","Poucas vezes","Não"]}),
 ("fontes","m","Quais fontes de proteína você mais consome?",1,{"op":["Ovos","Frango","Carne bovina","Carne suína","Peixe","Leite e derivados","Whey protein"]}),
 ("agua","t","Quanta água você bebe por dia?",1,{"ph":"Ex.: 1,5 litro"}),
 ("frutas","r","Com que frequência come frutas?",1,{"op":FREQ}),
 ("legumes","r","Com que frequência come legumes e verduras (crus ou cozidos)?",1,{"op":FREQ}),
 ("ultra","r","Com que frequência come ultraprocessados?",1,{"op":FREQ}),
 ("alcool","r","Consome bebida alcoólica?",1,{"op":["Nunca","Eventualmente","Toda semana"]}),
 ("fuma","r","Fuma?",1,{"op":["Não","Sim","Parei"]}),
 ("gosta","a","Quais alimentos você mais gosta?",1),
 ("aversao","a","Quais alimentos você não come de jeito nenhum?",1),
 ("dificuldade","a","Qual a sua maior dificuldade para comer bem ou seguir um plano alimentar?",1),
]),
("Movimento e intestino",None,[
 ("musculacao","r","Faz musculação?",1,{"op":["Não","1 a 2 vezes na semana","3 a 4 vezes na semana","5 vezes ou mais"]}),
 ("outro_exercicio","t","Faz outro exercício? Qual?",1),
 ("banheiro","r","Com que frequência vai ao banheiro?",1,{"op":["Todos os dias","Dia sim, dia não","Menos de 3 vezes na semana","Tenho prisão de ventre"]}),
 ("distensao","r","Sente a barriga muito estufada?",1,{"op":["Nunca","Às vezes","Com frequência"]}),
]),
("Rotina e bem-estar",None,[
 ("sono_nota","e","Que nota você dá para a qualidade do seu sono?",1,E10("péssimo","excelente")),
 ("sono_horas","t","Quantas horas você dorme por noite?",1),
 ("sono_horarios","t","Que horas costuma dormir e acordar?",1,{"ph":"Ex.: durmo 23h, acordo 6h30"}),
 ("estresse","e","Qual o seu nível de estresse?",1,E10("muito baixo","muito alto")),
 ("mastigacao","e","Como você avalia a sua mastigação?",1,E10("engulo quase sem mastigar","mastigo até ficar pastoso")),
 ("rotina","e","Que nota você dá para a organização da sua rotina?",1,E10("desorganizada","muito organizada")),
 ("mudar","e","O quanto você está disposto(a) a mudar seus hábitos?",1,{"de":0,"ate":10,"min":"nada","max":"totalmente"}),
]),
("Saúde",None,[
 ("doencas","m","Você tem alguma destas condições?",1,{"op":["Diabetes","Resistência à insulina","SOMP (antiga SOP)","Hipotireoidismo","Hipertensão","Gordura no fígado (esteatose)","Apneia do sono","Colesterol alto","Nenhuma"]}),
 ("bariatrica","r","Já fez cirurgia bariátrica?",1,{"op":["Sim","Não"]}),
 ("vesicula","r","Já retirou a vesícula?",1,{"op":["Sim","Não"]}),
 ("pancreatite","r","Tem histórico de pancreatite?",1,{"op":["Sim","Não"]}),
 ("medicamentos","a","Usa outros medicamentos? Quais?",1),
 ("suplementos","a","Quais suplementos você usa?",1),
 ("espera","a","O que você espera da consulta?",1),
]),
("Um dia na sua alimentação","Conte o que costuma comer em cada refeição: o quê, onde, em que horário e em que quantidade. Quanto mais detalhes, melhor.",[
 ("r_cafe","a","Café da manhã",1),
 ("r_almoco","a","Almoço",1),
 ("r_lanche","a","Lanche da tarde",1),
 ("r_jantar","a","Jantar ou lanche da noite",1),
]),
]
