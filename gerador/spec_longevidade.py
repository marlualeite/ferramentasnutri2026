SLUG="mapa-da-longevidade"
TITULO="Mapa da Longevidade"
H1="Mapa da <em>Longevidade</em>"
TEMPO="10 a 15 minutos"
INTRO="<p>Seja bem-vindo(a)! Este questionário é o nosso ponto de partida para cuidar da saúde, da força e da autonomia da paciente. Pode ser respondido por ela ou por quem cuida dela no dia a dia. Quanto mais completo, mais precisa e personalizada será a avaliação.</p>"
AGRADECE="respondente"
S=[
("Quem está respondendo",None,[
 ("quem","r","Quem está preenchendo este questionário?",1,{"op":["A própria paciente","Filho(a)","Sobrinho(a)","Cuidador(a)","Cônjuge","Outra pessoa"]}),
 ("respondente","t","Nome de quem está respondendo",1,{"ac":"name"}),
 ("whatsapp","t","Telefone ou WhatsApp para contato",1,{"ac":"tel","ph":"(61) 99999-9999"}),
 ("email","t","E-mail para contato",1,{"ac":"email"}),
]),
("Sobre a paciente",None,[
 ("nome","t","Nome completo da paciente",1),
 ("nasc","d","Data de nascimento",1),
 ("cidade","t","Cidade e estado onde mora",1),
 ("natal","t","Qual a cidade natal da paciente?",1),
 ("profissao","t","Qual a profissão dela, ou qual era antes de se aposentar?",1),
 ("gestacoes","r","Quantas gestações teve? (para mulheres)",0,{"op":["Nenhuma","Uma","Duas ou mais"]}),
]),
("O que trouxe vocês até aqui",None,[
 ("motivo","a","O que aconteceu recentemente que motivou a procura por acompanhamento nutricional?",1),
 ("preocupacao","a","Qual é a sua maior preocupação hoje?",1),
]),
("Saúde",None,[
 ("saude","m","Tem ou teve algum destes problemas de saúde?",1,{"op":["Diabetes tipo 1","Diabetes tipo 2","Colesterol ou triglicérides altos","Problemas do coração","Câncer","Hipotireoidismo","Anemia","Problemas respiratórios","Nenhum desses"]}),
 ("outras_doencas","a","Tem ou já teve alguma outra doença que não está na lista acima?",1,{"ajuda":"Psicossomáticas, gastrointestinais, hormonais…"}),
 ("diagnosticos","a","Possui diagnósticos médicos ativos? Quais?",1,{"ajuda":"Ex.: diabetes, hipertensão, insuficiência renal, Alzheimer em investigação."}),
 ("eventos","m","Nos últimos 12 meses, aconteceu algum destes eventos?",1,{"op":["Internação hospitalar","Cirurgia","Amputação","Feridas abertas","Infecção grave","Antibióticos por muito tempo","Uso de sonda","Internação em UTI","Nenhum desses"]}),
 ("internacao","t","Se houve internação, por quanto tempo?",0,{"ph":"Ex.: 10 dias"}),
 ("medicamentos","a","Liste os medicamentos em uso (nome, dose e frequência)",1),
 ("exames","r","Tem exames de sangue recentes?",1,{"op":["Sim, vou enviar pelo WhatsApp","Não, pode solicitar"]}),
]),
("Peso, apetite e mastigação",None,[
 ("perdeu_peso","r","Perdeu peso sem querer nos últimos meses?",1,{"op":["Sim","Não","Não sei"]}),
 ("quanto_perdeu","t","Se sim, quanto perdeu e em quanto tempo?",0,{"ph":"Ex.: 4 kg em 3 meses"}),
 ("apetite","r","O apetite diminuiu?",1,{"op":["Sim, muito","Um pouco","Não","Na verdade, aumentou"]}),
 ("boca","m","Marque o que se aplica:",1,{"op":["Usa prótese dentária","Tem os dentes naturais","Dificuldade para mastigar","Engasgos frequentes","Dificuldade para engolir"]}),
]),
("Autonomia e memória",None,[
 ("autonomia","m","O que a paciente consegue fazer sozinha?",1,{"op":["Alimentar-se","Tomar banho","Vestir-se","Levantar da cadeira sem ajuda","Caminhar dentro de casa","Sair de casa sozinha","Nenhuma dessas"]}),
 ("mobilidade","m","Usa algum apoio para se movimentar?",1,{"op":["Cadeira de rodas","Andador","Bengala","Prótese","Está acamada","Não usa nenhum"]}),
 ("memoria","m","Nos últimos meses, vocês perceberam alguma destas mudanças?",1,{"op":["Esquecimentos frequentes","Dificuldade para reconhecer pessoas","Confusão mental","Mudanças de comportamento ou humor","Dificuldade para organizar tarefas simples","Dificuldade para se alimentar sozinha","Nenhuma dessas"]}),
]),
("Intestino e bem-estar",None,[
 ("atividade","a","Pratica alguma atividade física? Qual?",1),
 ("urina","r","Qual a cor da urina, na maior parte do dia?",0,{"op":["Transparente","Clara","Levemente escura","Muito escura"]}),
 ("intestino","r","Como funciona o intestino?",0,{"op":["Vai todo dia","Dia sim, dia não","Vai a cada 3 dias ou mais","Tem prisão de ventre"]}),
 ("gi","a","Tem algum outro sintoma digestivo?",1,{"ajuda":"Ex.: azia, retenção, refluxo, barriga estufada."}),
 ("dor","e","Como está a dor hoje?",1,{"de":0,"ate":10,"min":"sem dor","max":"dor muito forte"}),
]),
("Alimentação",None,[
 ("carne","r","Em quantas refeições por dia costuma comer carne, frango, peixe ou ovos?",1,{"op":["1 refeição","2 refeições","3 ou mais"]}),
 ("consome","m","Consome com regularidade:",1,{"op":["Ovos","Leite","Iogurte","Queijo","Whey protein","Feijão, lentilha ou grão-de-bico","Nenhum desses"]}),
 ("restricoes","a","Tem alguma restrição alimentar?",1,{"ajuda":"Ex.: intolerância à lactose, alergia ao glúten, não come carne."}),
 ("suplementos","m","Já usou ou usa algum destes suplementos?",1,{"op":["Whey protein","Creatina","Ômega 3","Vitamina D","Cálcio","Colágeno","Magnésio","Complexo B","Ferro","Zinco","Nenhum"]}),
 ("outros_suplementos","a","Usa ou usou algum outro suplemento que não está na lista?",1),
 ("temperos","r","Usa temperos prontos para salgar a comida? (caldos, Sazón, shoyu, molhos prontos)",1,{"op":["Sim, com frequência","Às vezes","Não uso"]}),
 ("nutri_antes","r","Já foi a um(a) nutricionista antes?",1,{"op":["Sim, 1 vez","Mais de uma vez","Nunca, é a primeira vez"]}),
]),
("Um dia na alimentação","Conte o que a paciente costuma comer em cada refeição: o quê, onde, em que horário e em que quantidade. Quanto mais detalhes, melhor.",[
 ("r_cafe","a","Café da manhã",0),
 ("r_almoco","a","Almoço",0),
 ("r_lanche","a","Lanche da tarde",0),
 ("r_jantar","a","Jantar ou lanche da noite",0),
]),
]
