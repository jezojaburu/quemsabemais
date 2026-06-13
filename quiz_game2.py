import pygame
import sys
import random
import math
import time

# ─────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "Qual a única nação que se desprendeu da poderosa Alemanha durante a Segunda Guerra Mundial?",
        "options": ["A) União Soviética", "B) Tchecoslováquia", "C) Polônia", "D) Brasil"],
        "answer": 0,
        "points": 100,
    },
    {
        "question": "Qual é o conflito mais sangrento da Segunda Guerra Mundial?",
        "options": ["A) Stalingrado", "B) Normandia", "C) Pearl Harbor", "D) Invasão da Polônia"],
        "answer": 0,
        "points": 150,
    },
    {
        "question": "Quem escreveu 'Dom Casmurro'?",
        "options": ["A) José de Alencar", "B) Clarice Lispector", "C) Machado de Assis", "D) Jorge Amado"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual país atacou Pearl Harbor??",
        "options": ["A) Japão", "B) EUA", "C) Alemanha", "D) França"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Em que ano o homem pisou na Lua pela primeira vez?",
        "options": ["A) 1965", "B) 1969", "C) 1972", "D) 1957"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual foi o artilheiro da Copa do Mundo de 2022?",
        "options": ["A) Kylliam Mbappe", "B) Neymar Junior", "C) Lionel Messi", "D) Mauro Shampoo"],
        "answer": 0,
        "points": 150,
    },
    {
        "question": "Qual a comunidade de Russas mais próxima de Quixeré?",
        "options": ["A) Fradinho", "B) Canto da Cruz", "C) Mutirão", "D) Jaburu"],
        "answer": 3,
        "points": 250,
    },
    {
        "question": "Qual ninja de Naruto invoca o Madara durante a 4ª Grande Guerra ninja?",
        "options": ["A) Kabuto", "B) Orochimaru", "C) Sasuke", "D) Itachi"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Qual a Seleção com mais finais de Copa do Mundo disputadas?",
        "options": ["A) Brasil", "B) Alemanha", "C) Argentina", "D) Portugal"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual foi o primeiro Presidente do Brasil após a Ditadura Militar?",
        "options": ["A) Castelo Branco", "B) Lula", "C) José Sarney", "D) Tancredo Neves"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual desses nomes é mais raro?",
        "options": ["A) Kevilin", "B) Leoany", "C) Ravir", "D) Isael"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual é o maior planeta do Sistema Solar?",
        "options": ["A) Terra", "B) Saturno", "C) Júpiter", "D) Marte"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Quem pintou a Mona Lisa?",
        "options": ["A) Pablo Picasso", "B) Leonardo da Vinci", "C) Vincent van Gogh", "D) Michelangelo"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual é o oceano mais extenso do mundo?",
        "options": ["A) Atlântico", "B) Índico", "C) Ártico", "D) Pacífico"],
        "answer": 3,
        "points": 100,
    },
    {
        "question": "Quantos jogadores titulares tem um time de futebol em campo?",
        "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o animal terrestre mais rápido do mundo?",
        "options": ["A) Leão", "B) Guepardo", "C) Cavalo", "D) Avestruz"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em que continente está localizado o Egito?",
        "options": ["A) Ásia", "B) Europa", "C) África", "D) Oceania"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o resultado de 9 x 8?",
        "options": ["A) 63", "B) 72", "C) 81", "D) 64"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual desses é considerado o 'pai da computação'?",
        "options": ["A) Alan Turing", "B) Steve Jobs", "C) Bill Gates", "D) Nikola Tesla"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Qual gás os seres humanos precisam respirar para sobreviver?",
        "options": ["A) Hidrogênio", "B) Oxigênio", "C) Nitrogênio", "D) Gás carbônico"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quantos minutos tem uma partida normal de futebol (sem prorrogação)?",
        "options": ["A) 60", "B) 80", "C) 90", "D) 120"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o menor país do mundo em área territorial?",
        "options": ["A) Mônaco", "B) Vaticano", "C) San Marino", "D) Liechtenstein"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual desses elementos é um metal alcalino?",
        "options": ["A) Sódio", "B) Cloro", "C) Neônio", "D) Carbono"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Quem é o autor da saga 'Harry Potter'?",
        "options": ["A) J.R.R. Tolkien", "B) George R.R. Martin", "C) J.K. Rowling", "D) Stephen King"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é a moeda oficial do Japão?",
        "options": ["A) Won", "B) Yuan", "C) Iene", "D) Rupia"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual é o maior órgão do corpo humano?",
        "options": ["A) Fígado", "B) Coração", "C) Pele", "D) Pulmão"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Em que ano começou a Segunda Guerra Mundial?",
        "options": ["A) 1935", "B) 1939", "C) 1941", "D) 1945"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses países NÃO faz parte da América do Sul?",
        "options": ["A) Peru", "B) Bolívia", "C) Panamá", "D) Equador"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Quantos ossos tem o corpo humano adulto, aproximadamente?",
        "options": ["A) 186", "B) 206", "C) 226", "D) 246"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual é o nome do processo de transformação da água em vapor?",
        "options": ["A) Condensação", "B) Solidificação", "C) Evaporação", "D) Fusão"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses planetas é conhecido como o 'planeta vermelho'?",
        "options": ["A) Vênus", "B) Marte", "C) Mercúrio", "D) Netuno"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quem foi o primeiro presidente do Brasil?",
        "options": ["A) Getúlio Vargas", "B) Deodoro da Fonseca", "C) Dom Pedro II", "D) Juscelino Kubitschek"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual é o maior deserto do mundo?",
        "options": ["A) Saara", "B) Gobi", "C) Antártida", "D) Atacama"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Quantas cordas tem um violão tradicional?",
        "options": ["A) 4", "B) 5", "C) 6", "D) 7"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é a língua mais falada no mundo como idioma nativo?",
        "options": ["A) Inglês", "B) Espanhol", "C) Mandarim", "D) Hindi"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual desses é um sistema operacional?",
        "options": ["A) Python", "B) Linux", "C) HTML", "D) Excel"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual time venceu a primeira Copa do Mundo de futebol, em 1930?",
        "options": ["A) Brasil", "B) Argentina", "C) Itália", "D) Uruguai"],
        "answer": 3,
        "points": 250,
    },
    {
        "question": "Qual é a unidade básica de medida de força no Sistema Internacional?",
        "options": ["A) Joule", "B) Newton", "C) Watt", "D) Pascal"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Em que cidade fica a Torre Eiffel?",
        "options": ["A) Londres", "B) Roma", "C) Paris", "D) Berlim"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o sobrenome do cientista que propôs a Teoria da Relatividade?",
        "options": ["A) Newton", "B) Einstein", "C) Darwin", "D) Hawking"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quantos continentes existem no planeta Terra?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o rio mais extenso do mundo?",
        "options": ["A) Nilo", "B) Amazonas", "C) Mississippi", "D) Yangtzé"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses é um número primo?",
        "options": ["A) 9", "B) 15", "C) 17", "D) 21"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Em qual esporte é utilizada uma 'raquete' e uma 'rede' como em uma das modalidades mais populares?",
        "options": ["A) Vôlei", "B) Tênis", "C) Futebol", "D) Atletismo"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual é o nome do nosso satélite natural?",
        "options": ["A) Sol", "B) Lua", "C) Marte", "D) Estrela"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual desses compositores é considerado um dos principais nomes da música clássica?",
        "options": ["A) Beethoven", "B) Elvis Presley", "C) Bob Marley", "D) Mozart e Beethoven"],
        "answer": 3,
        "points": 200,
    },
    {
        "question": "Qual é a capital da França?",
        "options": ["A) Marselha", "B) Lyon", "C) Paris", "D) Nice"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Quantos lados tem um triângulo?",
        "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual é o nome do fenômeno que causa as marés nos oceanos?",
        "options": ["A) Vento", "B) Rotação da Terra", "C) Atração gravitacional da Lua", "D) Erupções vulcânicas"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Em que país se originou a pizza como a conhecemos hoje?",
        "options": ["A) França", "B) Espanha", "C) Itália", "D) Grécia"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o nome do processo pelo qual as plantas produzem seu alimento usando luz solar?",
        "options": ["A) Respiração", "B) Fotossíntese", "C) Digestão", "D) Fermentação"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses países possui a maior população do mundo atualmente?",
        "options": ["A) Estados Unidos", "B) China", "C) Índia", "D) Indonésia"],
        "answer": 2,
        "points": 250,
    },
    {
        "question": "Qual é o nome do criador da teoria da evolução das espécies?",
        "options": ["A) Charles Darwin", "B) Gregor Mendel", "C) Louis Pasteur", "D) Isaac Newton"],
        "answer": 0,
        "points": 150,
    },
    {
        "question": "Qual é o maior país do mundo em área territorial?",
        "options": ["A) China", "B) Estados Unidos", "C) Canadá", "D) Rússia"],
        "answer": 3,
        "points": 150,
    },
    {
        "question": "Quantas cores tem o arco-íris?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses instrumentos é classificado como de sopro?",
        "options": ["A) Violino", "B) Flauta", "C) Piano", "D) Bateria"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em que ano a internet começou a ser usada comercialmente em escala global?",
        "options": ["A) 1980", "B) 1991", "C) 2000", "D) 2005"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual é o nome do vulcão que destruiu a cidade de Pompeia, na Roma Antiga?",
        "options": ["A) Etna", "B) Vesúvio", "C) Krakatoa", "D) Fuji"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual é o resultado de 12 x 12?",
        "options": ["A) 124", "B) 144", "C) 134", "D) 154"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual desses animais é um mamífero?",
        "options": ["A) Tubarão", "B) Pinguim", "C) Morcego", "D) Jacaré"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é a capital da Itália?",
        "options": ["A) Milão", "B) Veneza", "C) Roma", "D) Nápoles"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Quem foi o líder da Índia conhecido por promover a resistência pacífica?",
        "options": ["A) Nelson Mandela", "B) Mahatma Gandhi", "C) Martin Luther King", "D) Dalai Lama"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses esportes faz parte dos Jogos Olímpicos de Inverno?",
        "options": ["A) Surfe", "B) Hóquei no gelo", "C) Vôlei de praia", "D) Maratona"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual é o nome da camada da atmosfera que protege a Terra dos raios ultravioleta?",
        "options": ["A) Troposfera", "B) Camada de ozônio", "C) Estratosfera inferior", "D) Mesosfera"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual desses países tem o formato de uma 'bota' em seu território?",
        "options": ["A) Espanha", "B) Grécia", "C) Itália", "D) Portugal"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Quantos jogadores compõem uma equipe de basquete em quadra?",
        "options": ["A) 5", "B) 6", "C) 7", "D) 11"],
        "answer": 0,
        "points": 100,
    },
    {
        "question": "Qual é o metal líquido à temperatura ambiente, usado em termômetros antigos?",
        "options": ["A) Ferro", "B) Mercúrio", "C) Chumbo", "D) Zinco"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual desses livros faz parte da mitologia grega?",
        "options": ["A) A Odisseia", "B) Os Lusíadas", "C) Dom Quixote", "D) A Divina Comédia"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Em qual país fica a famosa cidade de Machu Picchu?",
        "options": ["A) México", "B) Chile", "C) Peru", "D) Bolívia"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual é a fórmula química da água?",
        "options": ["A) CO2", "B) H2O", "C) O2", "D) NaCl"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual desses é considerado um dos sete continentes, conhecido por seu clima extremamente frio?",
        "options": ["A) Oceania", "B) Antártida", "C) Groenlândia", "D) Sibéria"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual é o nome do primeiro homem a viajar ao espaço?",
        "options": ["A) Neil Armstrong", "B) Yuri Gagarin", "C) Buzz Aldrin", "D) John Glenn"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Quantos planetas existem no Sistema Solar atualmente?",
        "options": ["A) 7", "B) 8", "C) 9", "D) 10"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual é a montanha mais alta do mundo?",
        "options": ["A) K2", "B) Monte Everest", "C) Aconcágua", "D) Kilimanjaro"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual desses é um sistema de escrita usado no Egito Antigo?",
        "options": ["A) Cirílico", "B) Hieróglifos", "C) Runas", "D) Cuneiforme"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual é a capital da Espanha?",
        "options": ["A) Barcelona", "B) Sevilha", "C) Madrid", "D) Valência"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Quantos minutos tem uma hora e meia?",
        "options": ["A) 60", "B) 75", "C) 90", "D) 120"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses é considerado o pai da física moderna por suas leis do movimento?",
        "options": ["A) Galileu Galilei", "B) Isaac Newton", "C) Nikola Tesla", "D) Albert Einstein"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual é o nome do oceano que fica entre a América e a Europa/África?",
        "options": ["A) Pacífico", "B) Índico", "C) Atlântico", "D) Ártico"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Em qual país está localizada a Grande Muralha?",
        "options": ["A) Japão", "B) Coreia do Sul", "C) China", "D) Mongólia"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses esportes utiliza um 'taco' e uma 'bola pequena' em campos abertos?",
        "options": ["A) Golfe", "B) Handebol", "C) Rúgbi", "D) Polo aquático"],
        "answer": 0,
        "points": 100,
    },
    {
        "question": "Qual é o nome da estrela mais próxima da Terra?",
        "options": ["A) Sirius", "B) Sol", "C) Alpha Centauri", "D) Betelgeuse"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quem foi o autor de 'Romeu e Julieta'?",
        "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Victor Hugo", "D) Oscar Wilde"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses países faz fronteira com o Brasil?",
        "options": ["A) Chile", "B) Equador", "C) Colômbia", "D) Panamá"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Qual é o gás mais abundante na atmosfera terrestre?",
        "options": ["A) Oxigênio", "B) Gás carbônico", "C) Nitrogênio", "D) Hidrogênio"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Qual desses é um tipo de dança de origem brasileira?",
        "options": ["A) Tango", "B) Samba", "C) Flamenco", "D) Salsa"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quantos lados tem um octógono?",
        "options": ["A) 6", "B) 7", "C) 8", "D) 9"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses cientistas é conhecido por descobrir a penicilina?",
        "options": ["A) Louis Pasteur", "B) Alexander Fleming", "C) Robert Koch", "D) Marie Curie"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual é a capital de Portugal?",
        "options": ["A) Porto", "B) Coimbra", "C) Lisboa", "D) Faro"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual desses planetas é conhecido por seus anéis visíveis e bem marcados?",
        "options": ["A) Júpiter", "B) Saturno", "C) Urano", "D) Netuno"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual é o nome do tratado que oficializou o fim da Primeira Guerra Mundial?",
        "options": ["A) Tratado de Versalhes", "B) Tratado de Paris", "C) Tratado de Tordesilhas", "D) Tratado de Yalta"],
        "answer": 0,
        "points": 250,
    },
 {
        "question": "Qual é o nome do encanador protagonista da franquia da Nintendo?",
        "options": ["A) Luigi", "B) Mario", "C) Wario", "D) Yoshi"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em 'Naruto', qual é o nome da vila onde o protagonista nasceu?",
        "options": ["A) Vila da Areia", "B) Vila da Folha", "C) Vila da Névoa", "D) Vila da Nuvem"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Qual jogador é conhecido como 'CR7'?",
        "options": ["A) Lionel Messi", "B) Neymar Jr.", "C) Cristiano Ronaldo", "D) Kylian Mbappé"],
        "answer": 2,
        "points": 100,
    },
    {
        "question": "Qual é o nome da espada que dá nome ao anime/mangá sobre caçadores de demônios?",
        "options": ["A) Bleach", "B) Demon Slayer", "C) Berserk", "D) Vagabond"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Em qual jogo o personagem 'Master Chief' é o protagonista?",
        "options": ["A) Gears of War", "B) Halo", "C) Call of Duty", "D) Destiny"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual seleção venceu a Copa do Mundo de 2022, no Catar?",
        "options": ["A) França", "B) Brasil", "C) Argentina", "D) Croácia"],
        "answer": 2,
        "points": 150,
    },
    {
        "question": "Qual é o nome do protagonista da série de games 'The Legend of Zelda'?",
        "options": ["A) Zelda", "B) Link", "C) Ganondorf", "D) Epona"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em 'One Piece', qual é o sonho do protagonista Monkey D. Luffy?",
        "options": ["A) Ser Hokage", "B) Tornar-se o Rei dos Piratas", "C) Derrotar todos os Titãs", "D) Ser o melhor treinador Pokémon"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Quantos jogadores reservas podem ser inscritos numa partida de futebol, segundo as regras mais comuns da FIFA (banco de reservas)?",
        "options": ["A) 5", "B) 7", "C) 9", "D) 12"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual é o nome da empresa criadora da franquia 'Pokémon'?",
        "options": ["A) Sony", "B) Sega", "C) Game Freak", "D) Capcom"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Qual anime é centrado em titãs gigantes que ameaçam a humanidade, vivendo cercada por muralhas?",
        "options": ["A) Attack on Titan", "B) Fullmetal Alchemist", "C) Tokyo Ghoul", "D) Death Note"],
        "answer": 0,
        "points": 100,
    },
    {
        "question": "Qual clube brasileiro é conhecido pelo apelido 'Mengão'?",
        "options": ["A) Fluminense", "B) Flamengo", "C) Vasco", "D) Botafogo"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em qual console foi lançado originalmente o jogo 'Sonic the Hedgehog'?",
        "options": ["A) Nintendo NES", "B) Sega Mega Drive", "C) PlayStation 1", "D) Atari 2600"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual é o nome do caderno sobrenatural usado pelo protagonista de 'Death Note'?",
        "options": ["A) Livro das Almas", "B) Death Note", "C) Caderno do Shinigami", "D) Livro da Morte"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Quantas Copas do Mundo a seleção brasileira de futebol já venceu (até 2022)?",
        "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Qual é o nome do vilão principal da franquia 'Sonic'?",
        "options": ["A) Bowser", "B) Dr. Eggman", "C) Ganon", "D) Sigma"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em 'Dragon Ball', qual é o nome do planeta natal de Goku?",
        "options": ["A) Namekusei", "B) Vegeta", "C) Terra", "D) Kaio"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual jogador brasileiro é conhecido como 'O Fenômeno'?",
        "options": ["A) Romário", "B) Ronaldo Nazário", "C) Ronaldinho Gaúcho", "D) Rivaldo"],
        "answer": 1,
        "points": 150,
    },
    {
        "question": "Qual desses jogos é um famoso 'battle royale'?",
        "options": ["A) Minecraft", "B) Fortnite", "C) FIFA", "D) The Sims"],
        "answer": 1,
        "points": 100,
    },
    {
        "question": "Em 'My Hero Academia', como são chamados os poderes especiais que a maioria das pessoas possui?",
        "options": ["A) Nen", "B) Quirks (Peculiaridades)", "C) Stands", "D) Jutsus"],
        "answer": 1,
        "points": 200,
    },
{
        "question": "Qual é o gentílico (nome dado aos nascidos) de Russas, Ceará?",
        "options": ["A) Russense", "B) Russano", "C) Russeiro", "D) Russaense"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Russas está localizada às margens de qual rio?",
        "options": ["A) Rio Acaraú", "B) Rio Poti", "C) Rio Jaguaribe", "D) Rio Coreaú"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Em que ano a Vila das Russas foi elevada à categoria de cidade?",
        "options": ["A) 1801", "B) 1859", "C) 1900", "D) 1937"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Em que ano o município passou a se chamar oficialmente apenas 'Russas'?",
        "options": ["A) 1859", "B) 1901", "C) 1937", "D) 1950"],
        "answer": 2,
        "points": 250,
    },
    {
        "question": "Qual era o nome da antiga fortificação, construída no curso baixo do Rio Jaguaribe, que deu origem à cidade de Russas?",
        "options": ["A) Forte Real de São Francisco Xavier da Ribeira do Jaguaribe", "B) Forte de Nossa Senhora do Rosário", "C) Forte de São Bernardo", "D) Forte do Icó"],
        "answer": 0,
        "points": 250,
    },
    {
        "question": "Segundo uma das tradições sobre a origem do nome 'Russas', viajantes que passavam pela região viam de longe formações de qual cor, criando a expressão 'terra das pedras ruças'?",
        "options": ["A) Azuladas", "B) Ruça (avermelhada/acinzentada)", "C) Esverdeadas", "D) Doiradas"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Qual universidade federal possui um campus instalado em Russas desde 2014?",
        "options": ["A) UFC - Universidade Federal do Ceará", "B) UFRN", "C) UECE", "D) UNILAB"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Qual famosa indústria de calçados está instalada em Russas e tem grande importância econômica para o município?",
        "options": ["A) Grendene", "B) Vulcabras", "C) Dakota Nordeste", "D) Azaleia"],
        "answer": 2,
        "points": 250,
    },
    {
        "question": "Qual é a data oficial de fundação/aniversário da cidade de Russas?",
        "options": ["A) 6 de agosto", "B) 15 de junho", "C) 9 de agosto", "D) 28 de julho"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Qual é o nome da entidade cultural russana dedicada a preservar a cultura regional, conhecida pela sigla ARCA?",
        "options": ["A) Academia de Música e Artes", "B) Academia Russana de Cultura e Arte", "C) Academia Cearense de Letras", "D) Instituto Histórico de Russas"],
        "answer": 1,
        "points": 250,
    },
 {
        "question": "Qual é o gentílico (nome dado aos nascidos) de Palhano, Ceará?",
        "options": ["A) Palhanense", "B) Palhaense", "C) Palhense", "D) Palhanês"],
        "answer": 0,
        "points": 200,
    },
    {
        "question": "Qual rio, afluente do Jaguaribe, banha a cidade de Palhano e dá nome ao município?",
        "options": ["A) Rio Banabuiú", "B) Rio Palhano", "C) Rio Acaraú", "D) Rio Quixeramobim"],
        "answer": 1,
        "points": 200,
    },
    {
        "question": "Em que ano Palhano foi elevado à categoria de município, se desmembrando de Russas?",
        "options": ["A) 1937", "B) 1958", "C) 1859", "D) 1990"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "Qual é a padroeira da cidade de Palhano, cuja imagem fica na praça da Igreja Matriz?",
        "options": ["A) Nossa Senhora Aparecida", "B) Santo Antônio", "C) Nossa Senhora da Conceição", "D) Nossa Senhora do Rosário"],
        "answer": 2,
        "points": 250,
    },
    {
        "question": "Qual era o nome do antigo povoado/sesmaria, ligado ao Tenente-Coronel Estêvão de Souza Palhano, que deu origem ao município de Palhano?",
        "options": ["A) Tabuleiro", "B) Cruz do Palhano", "C) Curtume", "D) Sítio Igreja"],
        "answer": 1,
        "points": 250,
    },
    {
        "question": "De qual aldeamento indígena surgiu a cidade de Quixeré?",
        "options": ["A) Tomé", "B) Lagoinha", "C) Tabuleiro", "D) Água Fria"],
        "answer": 2,
        "points": 200,
    },
    {
        "question": "Quixeré era distrito de qual município antes de se tornar município independente em 1957?",
        "options": ["A) Limoeiro do Norte", "B) Aracati", "C) Jaguaruana", "D) Russas"],
        "answer": 3,
        "points": 200,
    },
]
 
# ─────────────────────────────────────────────
#  CONFIGURAÇÕES DO JOGO
# ─────────────────────────────────────────────
WIN_SCORE    = 1500   # Pontuação para vencer
TURN_TIME    = 30     # Segundos por rodada
FPS          = 60
 
# ─────────────────────────────────────────────
#  PALETA DE CORES
# ─────────────────────────────────────────────
C_BG         = (13,  13,  26)
C_PANEL      = (22,  22,  45)
C_CARD       = (30,  30,  60)
C_CARD_HO    = (45,  35,  90)
C_PURPLE     = (124, 58,  237)
C_PURPLE_L   = (167, 112, 255)
C_GOLD       = (245, 158, 11)
C_GOLD_L     = (252, 196, 80)
C_WHITE      = (241, 245, 249)
C_GREY       = (148, 163, 184)
C_GREEN      = (16,  185, 129)
C_RED        = (239, 68,  68)
C_P1         = (99,  179, 237)   # azul player 1
C_P2         = (248, 113, 113)   # vermelho-rosado player 2
C_OVERLAY    = (0,   0,   0,  180)
 
pygame.init()
INFO = pygame.display.Info()
W, H = 1280, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("⚡ Quem Sabe Mais?")
clock = pygame.time.Clock()
 
# ─────────────────────────────────────────────
#  FONTES  (fallback para system font se não tiver)
# ─────────────────────────────────────────────
def load_font(size, bold=False):
    for name in ["Segoe UI", "Arial", "DejaVu Sans", "FreeSans"]:
        try:
            return pygame.font.SysFont(name, size, bold=bold)
        except Exception:
            pass
    return pygame.font.Font(None, size)
 
F_HUGE   = load_font(80, bold=True)
F_BIG    = load_font(48, bold=True)
F_MED    = load_font(32, bold=True)
F_BODY   = load_font(26)
F_SMALL  = load_font(20)
F_TINY   = load_font(16)
 
# ─────────────────────────────────────────────
#  LOGO PERSONALIZADO
# ─────────────────────────────────────────────
LOGO_PATH   = "logo.png"   # ← troque pelo caminho da sua imagem
LOGO_MAXW   = 420          # largura máxima do logo na tela de setup
LOGO_MAXH   = 220          # altura máxima do logo na tela de setup
 
def load_logo():
    try:
        img = pygame.image.load(LOGO_PATH).convert_alpha()
        iw, ih = img.get_size()
        scale = min(LOGO_MAXW / iw, LOGO_MAXH / ih, 1.0)
        new_size = (int(iw * scale), int(ih * scale))
        return pygame.transform.smoothscale(img, new_size)
    except Exception:
        return None
 
LOGO_IMG = load_logo()
 
# ─────────────────────────────────────────────
#  UTILITÁRIOS DE DESENHO
# ─────────────────────────────────────────────
def draw_rect_rounded(surf, color, rect, radius=16, alpha=None):
    if alpha is not None:
        tmp = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        pygame.draw.rect(tmp, (*color, alpha), (0, 0, rect[2], rect[3]), border_radius=radius)
        surf.blit(tmp, (rect[0], rect[1]))
    else:
        pygame.draw.rect(surf, color, rect, border_radius=radius)
 
def draw_text_centered(surf, text, font, color, cx, cy, shadow=None):
    if shadow:
        s = font.render(text, True, shadow)
        r = s.get_rect(center=(cx+2, cy+2))
        surf.blit(s, r)
    rendered = font.render(text, True, color)
    r = rendered.get_rect(center=(cx, cy))
    surf.blit(rendered, r)
    return r
 
def draw_text_left(surf, text, font, color, x, y):
    rendered = font.render(text, True, color)
    surf.blit(rendered, (x, y))
    return rendered.get_rect(topleft=(x, y))
 
def wrap_text(text, font, max_width):
    words = text.split()
    lines, line = [], []
    for word in words:
        test = " ".join(line + [word])
        if font.size(test)[0] <= max_width:
            line.append(word)
        else:
            if line:
                lines.append(" ".join(line))
            line = [word]
    if line:
        lines.append(" ".join(line))
    return lines
 
def draw_wrapped(surf, text, font, color, cx, top_y, max_width, line_gap=6):
    lines = wrap_text(text, font, max_width)
    total = len(lines) * (font.get_height() + line_gap) - line_gap
    y = top_y - total // 2
    for ln in lines:
        r = font.render(ln, True, color)
        surf.blit(r, (cx - r.get_width() // 2, y))
        y += font.get_height() + line_gap
    return y
 
def lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
 
def neon_glow(surf, color, rect, radius=16, layers=3):
    for i in range(layers, 0, -1):
        alpha = 40 - i * 8
        expand = i * 4
        r = (rect[0]-expand, rect[1]-expand, rect[2]+expand*2, rect[3]+expand*2)
        draw_rect_rounded(surf, color, r, radius+expand, alpha=alpha)
 
# ─────────────────────────────────────────────
#  PARTÍCULAS
# ─────────────────────────────────────────────
class Particle:
    def __init__(self, x, y, color):
        angle = random.uniform(0, 2*math.pi)
        speed = random.uniform(2, 8)
        self.x, self.y = x, y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed - random.uniform(1, 4)
        self.color = color
        self.life = 1.0
        self.decay = random.uniform(0.02, 0.05)
        self.size = random.randint(3, 8)
 
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.2
        self.life -= self.decay
        return self.life > 0
 
    def draw(self, surf):
        alpha = int(self.life * 255)
        r = max(1, int(self.size * self.life))
        tmp = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
        pygame.draw.circle(tmp, (*self.color, alpha), (r, r), r)
        surf.blit(tmp, (int(self.x)-r, int(self.y)-r))
 
particles = []
 
def burst(x, y, color, n=40):
    for _ in range(n):
        particles.append(Particle(x, y, color))
 
# ─────────────────────────────────────────────
#  ESTADOS DO JOGO
# ─────────────────────────────────────────────
STATE_SETUP      = "setup"
STATE_TRANSITION = "transition"
STATE_QUESTION   = "question"
STATE_FEEDBACK   = "feedback"
STATE_WINNER     = "winner"
STATE_TIE        = "tie"
 
# ─────────────────────────────────────────────
#  CLASSE PRINCIPAL DO JOGO
# ─────────────────────────────────────────────
class QuizGame:
    def __init__(self):
        self.reset()
 
    def reset(self):
        self.state           = STATE_SETUP
        self.players         = ["Jogador 1", "Jogador 2"]
        self.scores          = [0, 0]
        self.current_player  = 0          # 0 ou 1
        self.q_pool          = list(range(len(QUESTIONS)))
        random.shuffle(self.q_pool)
        self.q_index         = 0          # posição no pool
        self.current_q       = None
        self.selected        = None       # opção clicada
        self.correct         = None
        self.time_left       = TURN_TIME
        self.timer_start     = 0
        self.feedback_timer  = 0
        self.feedback_msg    = ""
        self.feedback_color  = C_WHITE
        self.winner          = None
        self.transition_t    = 0
        self.pulse_t         = 0          # para animações gerais
        self.setup_step      = 0          # 0=nome p1, 1=nome p2
        self.input_texts     = ["", ""]
        self.input_active     = [True, False]
        self.hover_option    = -1
        self.option_rects    = []
        self.anim_score      = [0, 0]     # para animar o placar subindo
        self.confetti        = []
 
    # ── INPUT TEXT ───────────────────────────
    def handle_setup_event(self, event):
        if event.type == pygame.KEYDOWN:
            idx = self.setup_step
            if event.key == pygame.K_RETURN:
                name = self.input_texts[idx].strip() or self.players[idx]
                self.players[idx] = name
                if self.setup_step == 0:
                    self.setup_step = 1
                    self.input_active = [False, True]
                else:
                    self.start_game()
            elif event.key == pygame.K_BACKSPACE:
                self.input_texts[idx] = self.input_texts[idx][:-1]
            elif len(self.input_texts[idx]) < 16:
                self.input_texts[idx] += event.unicode
 
    def start_game(self):
        self.state          = STATE_TRANSITION
        self.transition_t   = pygame.time.get_ticks()
        self.current_player = 0
 
    def next_turn(self):
        if self.q_index >= len(self.q_pool):
            # Acabaram as perguntas — vence quem tiver mais pontos
            self.declare_winner(force=True)
            return
        self.current_q    = QUESTIONS[self.q_pool[self.q_index]]
        self.q_index     += 1
        self.selected     = None
        self.correct      = None
        self.time_left    = TURN_TIME
        self.timer_start  = time.time()
        self.state        = STATE_QUESTION
        self.option_rects = []
 
    def answer(self, option_idx):
        if self.selected is not None:
            return
        self.selected = option_idx
        self.correct  = self.current_q["answer"]
        pts           = self.current_q["points"]
 
        if option_idx == self.correct:
            self.scores[self.current_player] += pts
            self.feedback_msg   = f"+{pts} pontos! ✓ Correto!"
            self.feedback_color = C_GREEN
            burst(W//2, H//2, C_GREEN, 60)
        else:
            self.feedback_msg   = f"Errou! ✗  Resposta: {chr(65+self.correct)}"
            self.feedback_color = C_RED
            burst(W//2, H//2, C_RED, 30)
 
        self.anim_score = list(self.scores)
        self.check_winner()
        self.feedback_timer = time.time()
        self.state = STATE_FEEDBACK
 
    def time_out(self):
        self.selected       = -1
        self.correct        = self.current_q["answer"]
        self.feedback_msg   = "Tempo esgotado!"
        self.feedback_color = C_GOLD
        burst(W//2, H//2, C_GOLD, 25)
        self.feedback_timer = time.time()
        self.state = STATE_FEEDBACK
 
    def check_winner(self):
        for i, s in enumerate(self.scores):
            if s >= WIN_SCORE:
                self.winner = i
                return True
        return False
 
    def declare_winner(self, force=False):
        if force:
            if self.scores[0] == self.scores[1]:
                self.state = STATE_TIE
                burst(W//2, H//2, C_GOLD, 80)
                burst(W//2, H//2, C_PURPLE_L, 80)
                return
            self.winner = 0 if self.scores[0] > self.scores[1] else 1
        self.state = STATE_WINNER
        burst(W//2, H//2, C_GOLD, 120)
 
    def after_feedback(self):
        if self.winner is not None:
            self.declare_winner()
            return
        self.current_player = 1 - self.current_player
        self.state           = STATE_TRANSITION
        self.transition_t    = pygame.time.get_ticks()
 
    # ─────────────────────────────────────────
    #  UPDATE
    # ─────────────────────────────────────────
    def update(self):
        global particles
        self.pulse_t = pygame.time.get_ticks() / 1000
 
        # animar placar suavemente
        for i in range(2):
            diff = self.scores[i] - self.anim_score[i]
            self.anim_score[i] += diff * 0.1
 
        # atualizar partículas
        particles = [p for p in particles if p.update()]
 
        if self.state == STATE_QUESTION:
            elapsed         = time.time() - self.timer_start
            self.time_left  = max(0, TURN_TIME - elapsed)
            if self.time_left == 0:
                self.time_out()
 
        if self.state == STATE_TRANSITION:
            elapsed = pygame.time.get_ticks() - self.transition_t
            if elapsed > 2200:
                self.next_turn()
 
        if self.state == STATE_FEEDBACK:
            elapsed = time.time() - self.feedback_timer
            if elapsed > 2.5:
                self.after_feedback()
 
    # ─────────────────────────────────────────
    #  DRAW — TELA DE SETUP
    # ─────────────────────────────────────────
    def draw_setup(self):
        screen.fill(C_BG)
        self._draw_grid()
 
        # Logo
        if LOGO_IMG:
            logo_rect = LOGO_IMG.get_rect(center=(W//2, 130))
            screen.blit(LOGO_IMG, logo_rect)
        else:
            draw_text_centered(screen, "⚡ QUIZ", F_HUGE, C_PURPLE_L, W//2, 120,
                               shadow=(50,20,100))
            draw_text_centered(screen, "PASSA OU REPASSA", F_MED, C_GOLD, W//2, 185)
 
        idx  = self.setup_step
        p_lbl = f"Nome do Jogador {idx+1}:"
        draw_text_centered(screen, p_lbl, F_MED, C_P1 if idx == 0 else C_P2, W//2, 310)
 
        # Caixa de texto
        box_rect = (W//2 - 220, 345, 440, 60)
        blink    = int(self.pulse_t * 2) % 2 == 0
        border_c = C_PURPLE if idx == 0 else C_RED
        neon_glow(screen, border_c, box_rect)
        draw_rect_rounded(screen, C_CARD, box_rect, radius=12)
        pygame.draw.rect(screen, border_c, box_rect, width=2, border_radius=12)
 
        shown = self.input_texts[idx] + ("|" if blink else " ")
        draw_text_centered(screen, shown, F_MED, C_WHITE, W//2, 375)
 
        draw_text_centered(screen, "Pressione ENTER para confirmar", F_SMALL, C_GREY, W//2, 440)
 
        # Dica de pontuação
        draw_text_centered(screen, f"Primeiro a conseguir {WIN_SCORE} pontos vence!", F_BODY, C_RED, W//2, 510)
        draw_text_centered(screen, f"{TURN_TIME} segundos por pergunta!", F_BODY, C_GREY, W//2, 550)
        draw_text_centered(screen, f"Por: Fagner, Jezo, Nicolas, Paulo e Rafael", F_BODY, C_GOLD, W//2, 600)
 
    # ─────────────────────────────────────────
    #  DRAW — TELA DE TRANSIÇÃO
    # ─────────────────────────────────────────
    def draw_transition(self):
        screen.fill(C_BG)
        self._draw_grid()
        elapsed = pygame.time.get_ticks() - self.transition_t
        t       = min(elapsed / 800, 1.0)  # fade in
        alpha   = int(t * 255)
 
        p_color = C_P1 if self.current_player == 0 else C_P2
        name    = self.players[self.current_player]
 
        # Card central
        card = (W//2 - 320, H//2 - 140, 640, 280)
        neon_glow(screen, p_color, card, layers=4)
        draw_rect_rounded(screen, C_PANEL, card, radius=24, alpha=230)
        pygame.draw.rect(screen, p_color, card, width=3, border_radius=24)
 
        icon = "🔵" if self.current_player == 0 else "🔴"
        draw_text_centered(screen, "VEZ DE", F_SMALL, C_GREY, W//2, H//2 - 70)
        draw_text_centered(screen, name.upper(), F_BIG, p_color, W//2, H//2 - 15,
                           shadow=(0,0,0))
        draw_text_centered(screen, f"Placar: {self.scores[self.current_player]} pts",
                           F_BODY, C_GOLD, W//2, H//2 + 60)
        draw_text_centered(screen, "Prepare-se!", F_SMALL, C_GREY, W//2, H//2 + 100)
 
        # Barra de espera
        prog = min(elapsed / 2200, 1.0)
        bar_w = int(500 * prog)
        draw_rect_rounded(screen, C_CARD, (W//2-250, H//2+130, 500, 8), radius=4)
        if bar_w > 0:
            draw_rect_rounded(screen, p_color, (W//2-250, H//2+130, bar_w, 8), radius=4)
 
        self._draw_scoreboard()
 
    # ─────────────────────────────────────────
    #  DRAW — PERGUNTA
    # ─────────────────────────────────────────
    def draw_question(self):
        screen.fill(C_BG)
        self._draw_grid()
        self._draw_scoreboard()
        self._draw_timer()
        self._draw_player_indicator()
 
        q = self.current_q
        # Card da pergunta
        q_rect = (60, 130, W - 120, 130)
        draw_rect_rounded(screen, C_PANEL, q_rect, radius=18)
        pygame.draw.rect(screen, C_PURPLE, q_rect, width=2, border_radius=18)
 
        draw_wrapped(screen, q["question"], F_MED, C_WHITE,
                     W//2, 200, W - 180, line_gap=8)
 
        # Pontos da pergunta
        pts_badge = (W - 170, 145, 100, 28)
        draw_rect_rounded(screen, C_GOLD, pts_badge, radius=8)
        draw_text_centered(screen, f"⭐ {q['points']} pts", F_TINY, C_BG,
                           W - 170 + 50, 145 + 14)
 
        # Opções 2x2
        ow, oh = (W - 160) // 2 - 10, 110
        ox_base = [80, 80 + ow + 20]
        oy_base = [295, 425]
 
        self.option_rects = []
        mouse_pos = pygame.mouse.get_pos()
 
        for i, opt in enumerate(q["options"]):
            col = i % 2
            row = i // 2
            rx  = ox_base[col]
            ry  = oy_base[row]
            rect = (rx, ry, ow, oh)
            self.option_rects.append(rect)
 
            hovering = (pygame.Rect(rect).collidepoint(mouse_pos)
                        and self.selected is None)
 
            # Cor do card
            if self.selected is not None:
                if i == self.correct:
                    bg   = (10, 60, 40)
                    bord = C_GREEN
                elif i == self.selected and i != self.correct:
                    bg   = (60, 10, 10)
                    bord = C_RED
                else:
                    bg, bord = C_CARD, C_PANEL
            else:
                bg   = C_CARD_HO if hovering else C_CARD
                bord = C_PURPLE_L if hovering else C_PURPLE
 
            if hovering:
                neon_glow(screen, bord, rect, radius=14, layers=2)
 
            draw_rect_rounded(screen, bg, rect, radius=14)
            pygame.draw.rect(screen, bord, rect, width=2, border_radius=14)
 
            # Letra da opção
            letter = chr(65 + i)
            letter_rect = (rx + 12, ry + oh//2 - 18, 36, 36)
            draw_rect_rounded(screen, bord, letter_rect, radius=8)
            draw_text_centered(screen, letter, F_BODY, C_BG,
                               rx + 30, ry + oh//2)
 
            # Texto da opção (sem o "A) " prefix pois a letra já foi desenhada)
            text = opt[3:].strip() if len(opt) > 2 and opt[1] == ')' else opt
            draw_wrapped(screen, text, F_BODY, C_WHITE,
                         rx + ow//2 + 20, ry + oh//2 + 4, ow - 80)
 
        for p in particles:
            p.draw(screen)
 
    # ─────────────────────────────────────────
    #  DRAW — FEEDBACK
    # ─────────────────────────────────────────
    def draw_feedback(self):
        self.draw_question()  # mantém a tela de pergunta por baixo
 
        # Overlay suave
        overlay = pygame.Surface((W, H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))
 
        # Badge central
        badge = (W//2 - 300, H//2 - 60, 600, 120)
        neon_glow(screen, self.feedback_color, badge, layers=4)
        draw_rect_rounded(screen, C_BG, badge, radius=20)
        pygame.draw.rect(screen, self.feedback_color, badge, width=3, border_radius=20)
        draw_text_centered(screen, self.feedback_msg, F_BIG, self.feedback_color,
                           W//2, H//2 + 5, shadow=(0, 0, 0))
 
        # Placar atualizado
        for i in range(2):
            cx = W//4 if i == 0 else 3*W//4
            draw_text_centered(screen, f"{int(self.anim_score[i])} pts",
                               F_MED, C_P1 if i==0 else C_P2, cx, H//2 + 100)
 
        for p in particles:
            p.draw(screen)
 
    # ─────────────────────────────────────────
    #  DRAW — VENCEDOR
    # ─────────────────────────────────────────
    def draw_winner(self):
        screen.fill(C_BG)
        self._draw_grid()
 
        t = self.pulse_t
        glow_alpha = int(80 + 60 * math.sin(t * 3))
        w_color = C_P1 if self.winner == 0 else C_P2
 
        # Raios de fundo
        for angle in range(0, 360, 20):
            rad = math.radians(angle + t * 30)
            x1, y1 = W//2, H//2
            x2 = x1 + math.cos(rad) * 600
            y2 = y1 + math.sin(rad) * 600
            pygame.draw.line(screen, (*w_color, 8),
                             (x1, y1), (int(x2), int(y2)), 2)
 
        # Card principal
        card = (W//2 - 360, H//2 - 200, 720, 400)
        neon_glow(screen, w_color, card, radius=28, layers=5)
        draw_rect_rounded(screen, C_PANEL, card, radius=28)
        pygame.draw.rect(screen, w_color, card, width=3, border_radius=28)
 
        draw_text_centered(screen, "🏆 VENCEDOR! 🏆", F_MED, C_GOLD, W//2, H//2 - 130)
        name = self.players[self.winner]
        draw_text_centered(screen, name.upper(), F_HUGE, w_color, W//2, H//2 - 50,
                           shadow=(0, 0, 0))
        draw_text_centered(screen, f"{self.scores[self.winner]} pontos",
                           F_BIG, C_GOLD, W//2, H//2 + 40)
 
        # Placar final
        for i in range(2):
            cx = W//2 - 160 + i * 320
            draw_text_centered(screen, self.players[i], F_SMALL,
                               C_P1 if i==0 else C_P2, cx, H//2 + 110)
            draw_text_centered(screen, f"{self.scores[i]} pts", F_MED,
                               C_WHITE, cx, H//2 + 145)
 
        draw_text_centered(screen, "Pressione R para jogar novamente  •  ESC para sair",
                           F_SMALL, C_GREY, W//2, H//2 + 200)
 
        for p in particles:
            p.draw(screen)
 
    # ─────────────────────────────────────────
    #  DRAW — EMPATE
    # ─────────────────────────────────────────
    def draw_tie(self):
        screen.fill(C_BG)
        self._draw_grid()
 
        t = self.pulse_t
        # Cor que alterna entre as cores dos dois jogadores
        mix = (math.sin(t * 2) + 1) / 2
        tie_color = lerp_color(C_P1, C_P2, mix)
 
        # Raios de fundo (alternando entre as cores dos jogadores)
        for angle in range(0, 360, 20):
            rad = math.radians(angle - t * 30)
            x1, y1 = W//2, H//2
            x2 = x1 + math.cos(rad) * 600
            y2 = y1 + math.sin(rad) * 600
            ray_color = C_P1 if (angle // 20) % 2 == 0 else C_P2
            pygame.draw.line(screen, (*ray_color, 8),
                             (x1, y1), (int(x2), int(y2)), 2)
 
        # Card principal
        card = (W//2 - 360, H//2 - 200, 720, 400)
        neon_glow(screen, tie_color, card, radius=28, layers=5)
        draw_rect_rounded(screen, C_PANEL, card, radius=28)
        pygame.draw.rect(screen, tie_color, card, width=3, border_radius=28)
 
        draw_text_centered(screen, "🤝 EMPATE! 🤝", F_MED, C_GOLD, W//2, H//2 - 130)
        draw_text_centered(screen, "NINGUÉM VENCEU", F_HUGE, tie_color, W//2, H//2 - 50,
                           shadow=(0, 0, 0))
        draw_text_centered(screen, f"Todos saíram com {self.scores[0]} pontos",
                           F_BIG, C_GOLD, W//2, H//2 + 40)
 
        # Placar final
        for i in range(2):
            cx = W//2 - 160 + i * 320
            draw_text_centered(screen, self.players[i], F_SMALL,
                               C_P1 if i==0 else C_P2, cx, H//2 + 110)
            draw_text_centered(screen, f"{self.scores[i]} pts", F_MED,
                               C_WHITE, cx, H//2 + 145)
 
        draw_text_centered(screen, "Pressione R para jogar novamente  •  ESC para sair",
                           F_SMALL, C_GREY, W//2, H//2 + 200)
 
        for p in particles:
            p.draw(screen)
 
    # ─────────────────────────────────────────
    #  WIDGETS REUTILIZÁVEIS
    # ─────────────────────────────────────────
    def _draw_grid(self):
        """Grade sutil de fundo para textura"""
        grid_surf = pygame.Surface((W, H), pygame.SRCALPHA)
        for x in range(0, W, 60):
            pygame.draw.line(grid_surf, (255,255,255,8), (x,0), (x,H))
        for y in range(0, H, 60):
            pygame.draw.line(grid_surf, (255,255,255,8), (0,y), (W,y))
        screen.blit(grid_surf, (0,0))
 
    def _draw_scoreboard(self):
        """Placar no topo"""
        panel_h = 92
        draw_rect_rounded(screen, C_PANEL, (0, 0, W, panel_h), radius=0)
        pygame.draw.line(screen, C_PURPLE, (0, panel_h), (W, panel_h), 2)
 
        # Player 1
        p1_active = (self.state == STATE_QUESTION and self.current_player == 0)
        c1 = C_P1 if p1_active else C_GREY
        if p1_active:
            neon_glow(screen, C_P1, (10, 6, 280, 80), layers=2)
            draw_rect_rounded(screen, (15, 30, 60, 80), (10, 6, 280, 80), radius=12)
            pygame.draw.rect(screen, C_P1, (10, 6, 280, 80), width=2, border_radius=12)
 
        draw_text_left(screen, self.players[0], F_BODY, c1, 22, 12)
        score_txt = F_BIG.render(f"{int(self.anim_score[0])}", True, c1)
        screen.blit(score_txt, (22, 38))
 
        # Barra de progresso P1
        prog1 = min(self.scores[0] / WIN_SCORE, 1.0)
        draw_rect_rounded(screen, C_CARD, (300, 66, W-600, 12), radius=6)
        if prog1 > 0:
            draw_rect_rounded(screen, C_P1,
                              (300, 66, int((W-600)*prog1), 12), radius=6)
 
        # Meta
        draw_text_centered(screen, f"META: {WIN_SCORE}", F_TINY, C_GREY, W//2, 36)
        draw_text_centered(screen, "⚡ QUIZ", F_SMALL, C_PURPLE_L, W//2, 58)
 
        # Barra de progresso P2
        prog2 = min(self.scores[1] / WIN_SCORE, 1.0)
        draw_rect_rounded(screen, C_CARD, (300, 14, W-600, 12), radius=6)
        if prog2 > 0:
            p2_bar_x = W - 300 - int((W-600)*prog2)
            draw_rect_rounded(screen, C_P2,
                              (p2_bar_x, 14, int((W-600)*prog2), 12), radius=6)
 
        # Player 2
        p2_active = (self.state == STATE_QUESTION and self.current_player == 1)
        c2 = C_P2 if p2_active else C_GREY
        if p2_active:
            neon_glow(screen, C_P2, (W-290, 6, 280, 80), layers=2)
            draw_rect_rounded(screen, (60, 15, 15, 80), (W-290, 6, 280, 80), radius=12)
            pygame.draw.rect(screen, C_P2, (W-290, 6, 280, 80), width=2, border_radius=12)
 
        score2_txt = F_BIG.render(f"{int(self.anim_score[1])}", True, c2)
        screen.blit(score2_txt, (W - 290 + 220 - score2_txt.get_width(), 38))
        name2_txt = F_BODY.render(self.players[1], True, c2)
        screen.blit(name2_txt, (W - 290 + 258 - name2_txt.get_width(), 12))
 
    def _draw_timer(self):
        """Barra de tempo — queima conforme o tempo passa"""
        t = self.time_left
        ratio = t / TURN_TIME
 
        # Cor que muda: verde → amarelo → vermelho
        if ratio > 0.5:
            color = lerp_color(C_GREEN, C_GOLD, 1 - (ratio - 0.5) * 2)
        else:
            color = lerp_color(C_GOLD, C_RED, 1 - ratio * 2)
 
        # Barra
        bar_rect = (60, 560, W - 120, 18)
        draw_rect_rounded(screen, C_CARD, bar_rect, radius=9)
        bar_w = int((W - 120) * ratio)
        if bar_w > 0:
            draw_rect_rounded(screen, color, (60, 560, bar_w, 18), radius=9)
 
        # Pulsa se <= 10s
        if t <= 10:
            pulse = 0.7 + 0.3 * math.sin(self.pulse_t * 8)
            tc = tuple(min(255, int(c * pulse)) for c in color)
        else:
            tc = color
 
        draw_text_centered(screen, f"⏱ {int(math.ceil(t))}s", F_MED, tc, W//2, 600)
 
    def _draw_player_indicator(self):
        """Mostra de quem é a vez embaixo"""
        p  = self.current_player
        name = self.players[p]
        col  = C_P1 if p == 0 else C_P2
        arrow = "▶" if p == 0 else "◀"
        msg = f"{arrow}  Vez de  {name.upper()}  {arrow}"
        draw_text_centered(screen, msg, F_SMALL, col, W//2, 650)
 
    # ─────────────────────────────────────────
    #  LOOP PRINCIPAL
    # ─────────────────────────────────────────
    def run(self):
        running = True
        while running:
            dt = clock.tick(FPS)
            self.update()
 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break
 
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                        break
                    if self.state == STATE_SETUP:
                        self.handle_setup_event(event)
                    if self.state == STATE_WINNER and event.key == pygame.K_r:
                        self.reset()
                    if self.state == STATE_TIE and event.key == pygame.K_r:
                        self.reset()
 
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.state == STATE_QUESTION and self.selected is None:
                        for i, rect in enumerate(self.option_rects):
                            if pygame.Rect(rect).collidepoint(event.pos):
                                self.answer(i)
                                break
 
            # Renderizar
            if self.state == STATE_SETUP:
                self.draw_setup()
            elif self.state == STATE_TRANSITION:
                self.draw_transition()
            elif self.state == STATE_QUESTION:
                self.draw_question()
            elif self.state == STATE_FEEDBACK:
                self.draw_feedback()
            elif self.state == STATE_WINNER:
                self.draw_winner()
            elif self.state == STATE_TIE:
                self.draw_tie()
 
            pygame.display.flip()
 
        pygame.quit()
        sys.exit()
 
# ─────────────────────────────────────────────
#  ENTRADA
# ─────────────────────────────────────────────
if __name__ == "__main__":
    game = QuizGame()
    game.run()