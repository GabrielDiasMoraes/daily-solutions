#!/usr/bin/env python3
"""Gera o site (PT na raiz, EN em /en/) a partir dos textos abaixo. Uso: python3 build.py
O HTML gerado é versionado: o GitHub Pages só serve os arquivos."""
import os, shutil, urllib.parse

BASE = "https://dailysolutions.dev.br/"
EMAIL = "contact.dailysolutions@gmail.com"
WEB = "https://cheflab.web.app"
STORE = None  # endereço da Google Play quando o app for publicado
GAME = "SlimeGeration"  # nome do jogo: troque só aqui
GAME_SLUG = "slimegeration"  # endereço das páginas (id do pacote); não mudar: o link vai para a Play
GAME_STORE = None  # endereço do jogo na Google Play quando for publicado

# ícones simples (24x24, traço) para os recursos do ChefLab
ICONS = {
  "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/><path d="M9 7h6"/>',
  "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
  "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
  "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
  "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>',
  "cart": '<path d="M3 4h2l2.5 11h10L20 7H6.5"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
  "share": '<path d="M12 15V3m0 0L8 7m4-4 4 4"/><path d="M5 12v8h14v-8"/>',
  "watch": '<rect x="7" y="6" width="10" height="12" rx="3"/><path d="M9 6l1-3h4l1 3M9 18l1 3h4l1-3"/>',
  "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
}
def icon(n): return f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'

L = {
 "pt": {
  "lang": "pt-BR", "name": "Português", "other": "en", "prefix": "",
  "nav": {"home": "Início", "chef": "ChefLab", "game": GAME, "priv": "Privacidade"},
  "skip": "Ir para o conteúdo", "switch": "Read in English",
  "meta_desc": "Daily Solutions: apps e ferramentas feitos por Gabriel Dias Moraes. ChefLab, " + GAME + ", Daily Notifications e Daily Asset Finder.",
  "home_title": "Daily Solutions",
  "hero_h": "Apps e ferramentas que facilitam o dia a dia.",
  "hero_p": "Feitos por Gabriel Dias Moraes: um caderno de receitas para a cozinha, um jogo de slimes e editores para quem desenvolve em Unity.",
  "apps": "Apps", "tools": "Ferramentas para Unity",
  "chef_card": "Caderno de receitas com etapas, timers, fotos, variações e lista de compras. Funciona sem internet e tem app para o relógio.",
  "more": "Saiba mais", "privacy": "Privacidade", "info": "Mais informações", "assetstore": "Ver todos na Unity Asset Store", "assetpkg": "Ver na Unity Asset Store", "shots_tool": "Veja no editor",
  "notif": "Editor fácil de instalar e manter para notificações push locais em iOS e Android.",
  "finder": "Ferramenta para o Unity Editor que encontra referências de assets entre assets e GameObjects de uma cena, sem rodar o Find References em cada objeto.",
  "contact": "Contato", "contact_p": "Dúvidas, sugestões ou problemas:",
  "chef_title": "ChefLab · Daily Solutions",
  "chef_h": "ChefLab",
  "chef_lead": "O seu caderno de receitas, feito para cozinhar de mãos sujas: etapas claras, timers que avisam na hora e tudo guardado no seu aparelho, com compartilhamento opcional.",
  "soon": "Em breve na Google Play", "play": "Disponível na Google Play", "web": "Abrir no navegador", "beta": "Participar do beta Android",
  "beta_subj": "Beta do ChefLab (Android)", "beta_body": "Quero participar do beta do ChefLab. O e-mail da minha conta Google (a do Android) é: ",
  "platforms": "Android · Wear OS · Web",
  "feat_h": "O que faz",
  "feats": [
    ("book", "Receitas estruturadas", "Ingredientes por grupo, rendimento escalável e etapas com timer."),
    ("screen", "Modo Bancada", "Tela grande e sempre acesa, com os ingredientes marcáveis e os passos à vista."),
    ("timer", "Timers com alarme", "Vários ao mesmo tempo, que tocam mesmo com a tela apagada."),
    ("camera", "Fotos dos pratos", "Pela câmera ou pela galeria, junto de cada receita."),
    ("layers", "Variações", "Receitas parecidas, como dry shake e reverse dry shake, viram abas na mesma página."),
    ("tag", "Técnicas", "Escreva o nome de uma técnica na etapa e o app completa com a explicação."),
    ("cart", "Lista de compras", "Montada a partir das receitas e agrupada por seção do mercado."),
    ("tag", "Modo profissional", "Cadastro de produtos com custo e calorias e ficha técnica de cada receita, com custo, calorias e preço de venda."),
    ("book", "Cadernos", "Vários cadernos, cada um com a sua cor e o seu ícone."),
    ("share", "Cozinhar em grupo", "Compartilhe um caderno por link de convite com quem cozinha com você."),
    ("camera", "Importar receitas", "Cole um texto ou fotografe a página de um caderno: o app monta a receita."),
    ("share", "Trocar receitas", "Exporte e importe arquivos .cheflab com amigos, sem perder as suas."),
  ],
  "watch_h": "No pulso",
  "watch_p": "No relógio Wear OS: mise en place, etapas e timers, com a coroa para rolar a lista, tile de compras e tile de timers. Se você usa uma pulseira sem aplicativos, como a Mi Band, o ChefLab manda o aviso de timer para ela.",
  "shots_h": "Telas", "shots": ["Celular", "Tablet", "Relógio"], "shot_ph": "Captura de tela em breve", "shot_alts": ["Caderno de receitas", "Importar receitas de texto ou foto", "Modo Bancada com timers", "Menu colorido pronto para imprimir", "Modo profissional: produtos", "Ficha técnica com custo e preço de venda", "Lista de compras no relógio", "Mise en place no relógio", "Etapa atual no relógio", "Timers no relógio"],
  "priv_h": "Privacidade em primeiro lugar",
  "priv_p": "Sem anúncios e sem rastreamento. As suas receitas ficam no seu aparelho; só saem dele se você escolher compartilhar um caderno, e a conta é opcional.",
  "priv_link": "Ler a Política de Privacidade",
  "pol_title": "Privacidade · ChefLab", "pol_h": "Política de Privacidade", "pol_sub": "ChefLab · atualizada em 24/12/2026",
  "pol": [
   ("", "O ChefLab é um caderno de receitas com timers, desenvolvido por Gabriel Dias Moraes (Daily Solutions). Contato: {mail}", None),
   ("O que o app faz com os seus dados", "O ChefLab não tem anúncios, rastreamento nem ferramentas de análise de uso, e não vende nem repassa os seus dados. As suas receitas, fotos, lista de compras e técnicas ficam <b>no seu aparelho</b> e você pode usar o app inteiro sem criar conta. Só saem dele se você <b>escolher compartilhar um caderno</b>, entrar com a conta Google ou conectar um assistente de IA (veja abaixo).", None),
   ("Registros de falhas", "Quando o app tem um erro, ele pode enviar um registro curto ao Firebase (Google Cloud): a mensagem de erro, o código, o tipo de navegador ou aparelho e, se houver, o identificador anônimo da sessão. Serve só para corrigir defeitos; não inclui o conteúdo das suas receitas.", None),
   ("Permissões e para que servem", None, [
     "<b>Câmera e fotos:</b> só quando você escolhe fotografar um prato ou escolher uma foto. A foto fica no seu aparelho.",
     "<b>Notificações e alarmes exatos:</b> para avisar, na hora certa, que um timer de cozinha terminou, mesmo com a tela apagada.",
     "<b>Dispositivos próximos (Bluetooth):</b> somente para saber se uma pulseira (por exemplo, Mi Band) está conectada e, assim, mandar avisos de timer para ela. O app não lê dados da pulseira nem faz pareamento.",
     "<b>Arquivos:</b> receitas são exportadas e importadas em arquivos <code>.cheflab</code> apenas quando você pede, usando o compartilhamento do próprio Android."]),
   ("Relógio Wear OS", "Se você usar o app no relógio, a receita em andamento e a lista de compras passam entre o seu celular e o seu relógio pelo serviço de comunicação do Google Play Services. Os dados não saem dos seus aparelhos.", None),
   ("Compartilhamento e conta (opcionais)", None, [
     "<b>Cadernos compartilhados:</b> quando você compartilha um caderno por link ou código de convite, o texto das receitas e as informações do caderno (nome, cor, ícone) são guardados no Firebase, serviço do Google (Google Cloud), para sincronizar entre as pessoas. Quem entra no caderno vê esse conteúdo e o nome (e, se houver, o e-mail) de quem participa. As fotos não são enviadas.",
     "<b>Identificador anônimo:</b> ao compartilhar um caderno, o app cria um identificador anônimo para saber quem é o dono do caderno e quem participa. Ele serve só para o funcionamento do app, não para rastrear você, e não está ligado ao seu nome nem ao seu e-mail. Se preferir, você pode entrar com a sua conta Google (nome e e-mail) para guardar os cadernos na nuvem e recuperá-los em outro aparelho. A conta é opcional: sem ela, e sem compartilhar, nada sai do aparelho.",
     "<b>Avisos (push):</b> se você ativar os avisos de cadernos compartilhados, o app guarda um token de notificação do seu aparelho, ligado ao identificador anônimo, e usa o serviço de mensagens do Firebase (Google) para entregar o aviso. Serve só para avisar que um caderno compartilhado mudou.",
     "<b>Parar e apagar:</b> o dono pode parar de compartilhar ou excluir o caderno, e isso o apaga da nuvem; quem participa pode sair, e todos ficam com a cópia no próprio aparelho. Em Configurações você pode apagar a sua conta e os dados dela na nuvem.",
     "<b>Arquivo <code>.cheflab</code>:</b> você também pode exportar e enviar um arquivo a outra pessoa. Quem recebe vê o que você enviou."]),
   ("Conector para assistentes de IA (opcional)", None, [
     "Se você conectar o ChefLab a um assistente como Claude, ChatGPT ou Gemini (veja <a href=\"../connector/\">como funciona</a>), os pedidos passam por um servidor nosso (mcp-cheflab.duckdns.org). Ele recebe do assistente o que você pediu e lê ou grava as suas receitas, categorias, produtos e fichas técnicas no Firebase, com as mesmas permissões que você tem no app. Ele não guarda cópia das receitas.",
     "O servidor guarda apenas os códigos de acesso da conexão (só a versão cifrada, ligada ao seu identificador do Firebase; o de uso vale 1 hora e o de renovação 30 dias, e são apagados quando vencem) e o nome e o endereço de retorno do assistente que se registrou.",
     "Para corrigir falhas, o servidor registra cada etapa da autorização (data, assistente, endereço de retorno e tipo de navegador), nunca o conteúdo das receitas nem os códigos. Esses registros servem só para diagnóstico e não são compartilhados.",
     "O que o assistente recebe segue a política de privacidade dele. Para encerrar a conexão, remova o ChefLab nos conectores do assistente; para apagar tudo, apague a conta em Configurações no app."]),
   ("Apagar os seus dados", "Desinstalar o app apaga tudo o que ele guardou. Você também pode apagar receitas, fotos e itens dentro do app.", None),
   ("Crianças", "O app não é direcionado a crianças.", None),
   ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None),
  ],

  "game_card": "Roguelite em que você cria gerações de slimes que tentam atravessar vilas cheias de torres e defensores. Grátis e sem anúncios.",
  "game_title": f"{GAME} · Daily Solutions",
  "game_lead": "Você não controla as torres: controla a evolução da tropa. Crie gerações de slimes, escolha quem passa os genes adiante e atravesse vilas defendidas. Grátis e sem anúncios.",
  "game_feats": [
    ("layers", "Evolução de verdade", "Um algoritmo genético: a cada geração você escolhe o critério de seleção, e os filhotes nascem dos sobreviventes."),
    ("tag", "Mutações e itens", "Uma carta de mutação por geração, além de itens para cada classe."),
    ("share", "Classes e fusões", "A classe é um gene. Há fusões de classes e receitas escondidas."),
    ("screen", "Roguelite", "Três regiões com mapa de caminhos, vilas geradas a cada run, elites, encontros e chefes. Runs normais ou rápidas."),
    ("lock", "Vilas que se defendem", "Torres de vários tipos, defensores e uma vila que se adapta à sua tropa."),
    ("book", "Entre uma run e outra", "DNA, Laboratório, bestiário, fundadores, desafios, níveis de alerta e modo sem fim."),
    ("camera", "Conheça a tropa", "Ficha de cada slime, notas, regras de cor e diário da run."),
    ("watch", "Offline, no celular e no tablet", "Não precisa de internet. Jogue em pé ou deitado."),
  ],
  "game_shot_alts": ["Slimes atravessando uma vila com canhões", "Fim da geração: escolha de mutação e de quem passa os genes", "Mapa da região com as próximas paradas"],
  "game_priv_p": "Sem anúncios, sem conta e sem rastreamento. O jogo não se conecta à internet e o progresso é salvo no seu aparelho.",
  "game_pol_title": f"Privacidade · {GAME}", "game_pol_sub": f"{GAME} · atualizada em 02/01/2027",
  "game_pol": [
   ("", f"{GAME} é um jogo para Android em que você cria gerações de slimes, desenvolvido por Gabriel Dias Moraes (Daily Solutions). Contato: {{mail}}", None),
   ("O que o jogo faz com os seus dados", "O jogo <b>não coleta, não envia e não compartilha</b> dados pessoais. Não tem conta, anúncios, compras, rastreamento nem ferramentas de análise, e não pede permissão de acesso à internet.", None),
   ("O que fica salvo no aparelho", "As configurações, o progresso (DNA, melhorias, bestiário, fundadores e desafios) e a run em andamento ficam em arquivos na área privada do app, no seu aparelho.", None),
   ("Permissões", None, ["<b>Vibração:</b> para vibrar nos toques e prêmios. Dá para desligar nas configurações do jogo."]),
   ("Backup e diagnósticos do Android", "Se o backup do Android estiver ligado, o sistema pode copiar os arquivos do jogo para a sua conta Google ou para um aparelho novo. Essa cópia é controlada por você e pelo Google; nós não temos acesso a ela. Conforme os ajustes do seu aparelho, o Android e a Google Play também podem enviar relatórios de falhas e de desempenho, que o Google pode mostrar ao desenvolvedor.", None),
   ("Apagar os seus dados", "Desinstalar o jogo ou limpar os dados dele nos ajustes do Android apaga os arquivos do aparelho. Se houver uma cópia no backup do Google, ela pode ser restaurada numa nova instalação; apague-a nos ajustes de backup da sua conta.", None),
   ("Crianças", "O jogo não é direcionado a crianças.", None),
   ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None),
  ],

  "req": "Requisitos", "howto": "Como usar", "code": "No código", "editor": "No editor",
  "tool_priv": "Política de Privacidade", "back_home": "Voltar para todos os projetos", "back_all": "Todos os projetos", "back_home_nav": "Início",
  "tools_pages": {
   "notif": {"slug": "daily-notifications", "title": "Daily Notifications · Daily Solutions", "h": "Daily Notifications",
     "lead": "Plugin fácil de instalar e usar para notificações push locais em iOS e Android, com manutenção simples das notificações por asset bundles.",
     "req": ["Unity 2018.3 ou superior", "Android 4.4+ (API 19)", "iOS 10.0+"],
     "code_intro": "Primeiro, inicialize o plugin passando o objeto <code>DaysNotificationConfigurationItem</code>, que pode ser criado manualmente ou carregado por Addressables.",
     "code_manual": "Manualmente:", "code_addr": "Por Addressables:",
     "code_post": "Dá para postar a notificação pela chave dela ou criando os dados em tempo de execução.",
     "code_key": "Com a chave:", "code_rt": "Criando e postando em tempo de execução:",
     "code_more": "Para mais informações, veja o sample do pacote.",
     "ed_android": "Para notificações de <b>Android</b> (apenas), crie primeiro a configuração de canal:",
     "ed_android_steps": [
       "Abra o menu <code>Daily Solutions/Daily Notifications/Android Channel Configuration</code>.",
       "Clique em <b>Add New</b> para criar uma configuração de canal.",
       "Defina o <b>Channel ID</b>, usado para acessar o canal em tempo de execução. O jogador não o vê.",
       "Defina o <b>Channel Name</b>, que o jogador vê.",
       "Defina a <b>Channel Description</b>, que o jogador vê.",
       "Defina o <b>Importance Level</b>, para o Android avisar o jogador com a importância certa (veja <a href=\"https://developer.android.com/guide/topics/ui/notifiers/notifications#importance\">este link</a>).",
       "Use os <b>Extra Values</b> para deixar a notificação mais única."],
     "ed_notif": "Depois, crie a configuração da notificação:",
     "ed_notif_steps": [
       "Abra o menu <code>Daily Solutions/Daily Notifications/Notification Editor</code>.",
       "Clique em <b>Add New</b> para criar uma configuração de notificação.",
       "Defina a <b>NotificationKey</b>, para acessar a configuração em tempo de execução.",
       "Se quiser um identificador, ative <b>Has Identifier?</b> e defina o valor.",
       "Defina o <b>Notification Title</b>, o título que aparece para o jogador.",
       "Defina a <b>Notification Desc</b>, a descrição que aparece para o jogador.",
       "Defina o <b>Notification Subtitle</b> (só iOS), o subtítulo.",
       "Defina o <b>Fire Time</b>: quantos segundos depois do post a notificação dispara. Para um horário e minuto específicos, ative <b>Use Absolute Time</b>.",
       "<b>Small Icon</b> e <b>Large Icon</b> são os ícones mostrados na notificação.",
       "Use o <b>Notification Style</b> (só Android) para alternar entre notificação normal e Big Text Style.",
       "No Android, defina o <b>Channel ID</b> do canal em que a notificação será postada."]},
   "finder": {"slug": "daily-asset-finder", "title": "Daily Asset Finder · Daily Solutions", "h": "Daily Asset Finder",
     "lead": "Ferramenta do Unity Editor que encontra referências de assets entre todos os outros assets e os GameObjects da cena, sem rodar o Find References em cada objeto.",
     "req": ["Unity 2018.1 ou superior"],
     "why": "É muito útil com <a href=\"https://unity.com/pt/how-to/architect-game-code-scriptable-objects\">Scriptable Object Architecture</a>: fica fácil achar as referências de cada Scriptable Object no projeto e na hierarquia da cena atual. Funciona com qualquer tipo de asset, não só Scriptable Objects.",
     "steps": [
       "Para as referências do projeto, primeiro faça o cache das referências de todos os assets. Pode demorar, então versione o arquivo <code>CacheReferece.asset</code> quando terminar. Use o menu <code>Tools/Daily Solutions/Daily Asset Finder/Cache References</code> e espere terminar. (No futuro será possível fazer cache de um arquivo ou de uma pasta recursivamente.)",
       "Selecione o asset na janela Project: aparecem indicadores na própria janela Project e também na janela Hierarchy.",
       "A <b>seta vermelha para a esquerda</b> indica que aquele item referencia o asset selecionado; a <b>seta vermelha para baixo</b> indica que o GameObject é pai de um GameObject que referencia o asset selecionado.",
       "<b>Game Refs</b> abre a lista de GameObjects que referenciam o asset; <b>Proj. Refs</b> abre a lista de assets do projeto que referenciam o asset. Clique em cada botão para ver onde o item está."]},
  },
  "gpol": {
   "title": "Privacidade · Daily Solutions", "h": "Política de Privacidade da Daily Solutions", "sub": "Conta e site · atualizada em 27/11/2026",
   "apps_h": "Políticas por app e ferramenta", "apps_p": "Cada app e ferramenta tem a sua própria política, na página do projeto.", "apps_link": "Ver os projetos",
   "sections": [
    ("", "A Daily Solutions é o nome sob o qual Gabriel Dias Moraes publica apps e ferramentas. Contato: {mail}", None),
    ("Dados que coletamos", "Pela conta Daily Solutions e por este site, <b>não coletamos dados pessoais</b>. Não usamos cookies, anúncios, rastreamento nem ferramentas de análise. Se você escrever para o e-mail de contato, usamos o seu e-mail e a sua mensagem apenas para responder, e não os compartilhamos.", None),
    ("Hospedagem do site", "O site é servido pelo GitHub Pages. O GitHub pode registrar dados técnicos de acesso, como o endereço IP, conforme a política de privacidade dele. Nós não temos acesso a esses registros.", None),
    ("Lojas e terceiros", "Compras e downloads acontecem na Google Play ou na Unity Asset Store, que tratam os dados de pagamento e de conta sob as políticas próprias. Nós não recebemos dados de pagamento.", None),
    ("Crianças", "Os nossos apps e o site não são direcionados a crianças.", None),
    ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None)]},
  "tpol": {
   "notif": {"title": "Privacidade · Daily Notifications", "h": "Política de Privacidade", "sub": "Daily Notifications · atualizada em 27/11/2026",
    "sections": [
     ("", "O Daily Notifications é um plugin do Unity para notificações push locais, desenvolvido por Gabriel Dias Moraes (Daily Solutions). Contato: {mail}", None),
     ("O que o plugin faz com dados", "O plugin <b>não coleta, não envia e não compartilha</b> dados pessoais, e não se conecta a servidores do desenvolvedor. As notificações são locais: são agendadas e exibidas pelo próprio aparelho.", None),
     ("Para quem desenvolve jogos", "O plugin roda dentro do seu jogo. O título e o texto das notificações são os que você configurar, e eles ficam no aparelho do jogador. Se o seu jogo coletar dados por outros meios, a política de privacidade do seu jogo é de sua responsabilidade.", None),
     ("Permissões", "No Android recente, o sistema pede ao jogador a permissão de notificações; o jogador pode negá-la ou mudá-la nos ajustes do aparelho.", None),
     ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None)]},
   "finder": {"title": "Privacidade · Daily Asset Finder", "h": "Política de Privacidade", "sub": "Daily Asset Finder · atualizada em 27/11/2026",
    "sections": [
     ("", "O Daily Asset Finder é uma ferramenta do Unity Editor, desenvolvida por Gabriel Dias Moraes (Daily Solutions). Contato: {mail}", None),
     ("O que a ferramenta faz com dados", "A ferramenta <b>não coleta, não envia e não compartilha</b> dados pessoais, e não se conecta à internet. Ela só lê os assets do seu projeto, dentro do Unity Editor, e guarda o cache de referências no próprio projeto (arquivo <code>CacheReferece.asset</code>).", None),
     ("Builds do jogo", "É uma ferramenta de editor: ela não faz parte do jogo que você publica.", None),
     ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None)]},
  },
  "del_title": "Excluir conta e dados · ChefLab", "del_h": "Excluir conta e dados", "del_sub": "ChefLab · Daily Solutions · atualizada em 09/12/2026",
  "del": [
   ("", "O ChefLab não exige conta: você pode usar o app inteiro sem entrar. A conta Google é opcional e serve para compartilhar cadernos e guardá-los na nuvem. Esta página explica como pedir a exclusão da conta e dos dados que o app guarda na nuvem.", None),
   ("Como excluir pelo app", None, [
     "Abra o ChefLab e vá em <b>Configurações</b>.",
     "Em <b>Conta</b>, toque em <b>Excluir conta</b>.",
     "Confirme. O app pede o login do Google de novo para garantir que é você."]),
   ("O que é apagado", None, [
     "Os cadernos que são seus e foram compartilhados são apagados da nuvem, para todas as pessoas que participam.",
     "Você sai dos cadernos que são de outras pessoas.",
     "As suas informações de conta e de participante (nome e e-mail) guardadas na nuvem, o token de avisos (push) e o identificador anônimo ligado a elas."]),
   ("O que continua", "As cópias dos cadernos que estão no seu aparelho continuam nele. Para apagá-las, exclua os cadernos no app ou desinstale o ChefLab.", None),
   ("Só apagar alguns dados", "Sem excluir a conta, você pode excluir ou parar de compartilhar um caderno (o dono) ou sair dele (quem participa). Isso apaga o caderno da nuvem ou remove você dele.", None),
   ("Sem acesso ao app", "Se você não consegue abrir o app, escreva para {mail} dizendo o e-mail da sua conta Google e pedindo a exclusão. Respondemos para confirmar.", None),
  ],
  "nav_sup": "Suporte", "conn_link_h": "No seu assistente de IA", "conn_link_p": "Conecte o ChefLab ao Claude, ao ChatGPT ou ao Gemini e cuide das receitas pela conversa.", "conn_link": "Como conectar",
  "conn_title": "Conector para assistentes de IA · ChefLab", "conn_h": "ChefLab no seu assistente", "conn_sub": "Seu caderno de receitas, agora na conversa.",
  "conn_desc": "Conector do ChefLab para Claude, ChatGPT e Gemini: busque, crie e edite receitas e fichas técnicas na conversa.",
  "conn": [
   ("", "O conector do ChefLab deixa o Claude, o ChatGPT e o Gemini lerem e gravarem nos seus cadernos de receitas: o que você pede na conversa aparece no app, no celular, no tablet e no relógio.", None),
   ("Antes de conectar", None, [
     "Use o ChefLab no Android ou em <a href=\"https://cheflab.web.app\">cheflab.web.app</a> e entre com a sua conta Google (<b>Configurações › Conta</b>). O assistente só vê os cadernos guardados na nuvem: os seus, depois do login, e os que compartilharam com você. Receitas que estão só no aparelho não aparecem.",
     "Endereço do conector: <code>https://mcp-cheflab.duckdns.org/mcp</code>"]),
   ("Conectar", None, [
     "<b>Claude:</b> abra <a href=\"https://claude.ai/directory/connectors/cheflab\">ChefLab no diretório do Claude</a> e toque em <b>Conectar</b>, ou procure ChefLab em <b>Configurações › Conectores › Procurar conectores</b>.",
     "<b>Outros assistentes:</b> procure ChefLab na lista de conectores ou apps. Se ainda não estiver lá, adicione um conector personalizado com o endereço acima.",
     "Na janela do ChefLab que abrir, toque em <b>Entrar com Google e autorizar</b>. Confira o nome do assistente e o site para onde você vai voltar.",
     "Volte à conversa e peça, por exemplo: “quais receitas do meu caderno levam gengibre?”"]),
   ("O que o assistente pode fazer", None, [
     "<b>Ler:</b> cadernos, categorias, receitas completas, a sua lista de produtos e as fichas técnicas.",
     "<b>Criar e alterar:</b> receitas, variações, sub-receitas, categorias, produtos e os parâmetros da ficha técnica (margem, preço, porções).",
     "<b>Não pode:</b> excluir nada, ver ou enviar fotos, ver receitas que estão só no seu aparelho.",
     "Em cadernos compartilhados ele respeita o seu papel: dono e editor gravam, leitor só lê. O que ele grava aparece para todos do caderno."]),
   ("Exemplos de pedidos", None, [
     "Salve esta receita de molho de tomate no caderno Básicos.",
     "Monte a lista de ingredientes da lasanha para 12 pessoas.",
     "Quanto custa uma porção do risoto de cogumelos e por quanto vender com margem de 70%?",
     "Crie uma variação do Whisky Sour com reverse dry shake."]),
   ("Ferramentas", "Leitura: <code>guide</code>, <code>list_notebooks</code>, <code>search_recipes</code>, <code>get_recipe</code>, <code>list_categories</code>, <code>list_products</code>, <code>get_ficha</code>, <code>expand_recipe_ingredients</code>. Escrita: <code>create_recipe</code>, <code>update_recipe</code>, <code>create_category</code>, <code>rename_category</code>, <code>upsert_product</code>, <code>set_ficha</code>.", None),
   ("Desconectar", "Remova o ChefLab nos conectores do assistente. O acesso usa um código que vale 1 hora e uma renovação que vence em 30 dias. Para apagar a conta e os dados na nuvem, use Configurações no app.", None),
   ("Privacidade e ajuda", "<a href=\"../privacy/\">Política de privacidade</a> · <a href=\"../terms/\">Termos de uso</a> · <a href=\"../support/\">Suporte</a>", None),
  ],
  "sup_title": "Suporte · ChefLab", "sup_h": "Suporte", "sup_sub": "ChefLab · Daily Solutions",
  "sup": [
   ("", "Escreva para {mail} com o assunto “ChefLab”. Se for sobre o conector, diga qual assistente você usa (Claude, ChatGPT ou Gemini), o que pediu e a mensagem de erro, se houver.", None),
   ("Problemas comuns com o conector", None, [
     "<b>“Este pedido venceu ou não existe”:</b> a janela de autorização vale 10 minutos. Volte ao assistente e conecte de novo.",
     "<b>“É preciso uma conta Google”:</b> o conector só funciona com login Google. Entre com o Google no app e tente de novo.",
     "<b>Minhas receitas não aparecem:</b> o assistente só vê cadernos guardados na nuvem. Entre com o Google no app (Configurações › Conta) e abra o app uma vez para sincronizar.",
     "<b>“Permissão negada”:</b> você é leitor naquele caderno. Peça ao dono para mudar o seu papel para editor.",
     "<b>O assistente gravou algo errado:</b> corrija no app. O conector nunca exclui receitas."]),
   ("Como conectar", "Passo a passo e o que o assistente pode fazer: <a href=\"../connector/\">ChefLab no seu assistente</a>.", None),
   ("Desconectar e apagar dados", "Remova o ChefLab nos conectores do assistente. Para apagar a conta e os dados na nuvem, use Configurações no app, veja <a href=\"../delete-account/\">Excluir conta e dados</a> ou escreva para o e-mail acima.", None),
   ("Falha de segurança", "Se achar uma falha de segurança, escreva para o mesmo e-mail com o assunto “Segurança”. Por favor, não publique os detalhes antes da nossa resposta.", None),
  ],
  "terms_title": "Termos de uso · ChefLab", "terms_h": "Termos de uso", "terms_sub": "ChefLab · em vigor desde 24/12/2026",
  "terms": [
   ("", "Estes termos valem para o app ChefLab (Android, site e relógio) e para o conector do ChefLab para assistentes de IA. O ChefLab é oferecido pela Daily Solutions (Gomes Dias Moraes Ltda, CNPJ 59.437.478/0001-26, Curitiba/PR). Ao usar o app ou o conector, você concorda com estes termos e com a <a href=\"../privacy/\">política de privacidade</a>.", None),
   ("Suas receitas são suas", "O conteúdo que você cria ou importa continua seu. Você nos autoriza apenas a guardar e sincronizar esse conteúdo para o app e o conector funcionarem, e a mostrá-lo às pessoas com quem você compartilhar um caderno.", None),
   ("Conta e cadernos compartilhados", "O app funciona sem conta. Compartilhar cadernos, guardar na nuvem e usar o conector pedem login (o conector exige conta Google). Você cuida do acesso à sua conta. Quem tem papel de dono ou editor num caderno compartilhado pode alterar as receitas dele, inclusive por um assistente conectado.", None),
   ("Conector para assistentes de IA", "Claude, ChatGPT, Gemini e outros assistentes são serviços de terceiros, com termos e políticas próprios. Quando você conecta um deles, ele lê e grava nos seus cadernos conforme o que você pede. Respostas de IA podem ter erros: confira quantidades, tempos, temperaturas, alergênicos, custos e preços antes de cozinhar, servir ou vender. Você pode desconectar a qualquer momento nas configurações do assistente.", None),
   ("Uso aceitável", "Não use o ChefLab para violar a lei ou direitos de outras pessoas, para enviar conteúdo malicioso, nem para tentar acessar dados de outros usuários ou sobrecarregar o serviço. Podemos limitar ou suspender o acesso de quem fizer isso.", None),
   ("Disponibilidade e responsabilidade", "Fazemos o possível para manter o app e o conector funcionando, mas eles podem ter falhas ou ficar fora do ar, e recursos podem mudar ou ser descontinuados. Na medida permitida pela lei, o ChefLab é oferecido como está, e não respondemos por perdas indiretas decorrentes do uso. Isso não afasta os direitos que a lei garante a você como consumidor.", None),
   ("Encerramento", "Você pode parar de usar a qualquer momento e apagar a conta e os dados na nuvem em Configurações no app.", None),
   ("Mudanças e lei aplicável", "Se estes termos mudarem, a nova versão aparece nesta página, com a data. Valem as leis do Brasil. Dúvidas: {mail}.", None),
  ],
  "nf_title": "Página não encontrada", "nf_p": "Esse endereço não existe.", "nf_back": "Voltar ao início",
  "footer": "Gomes Dias Moraes Ltda · CNPJ 59.437.478/0001-26 · Curitiba/PR",
 },
 "en": {
  "lang": "en", "name": "English", "other": "pt", "prefix": "en/",
  "nav": {"home": "Home", "chef": "ChefLab", "game": GAME, "priv": "Privacy"},
  "skip": "Skip to content", "switch": "Ler em português",
  "meta_desc": "Daily Solutions: apps and tools by Gabriel Dias Moraes. ChefLab, " + GAME + ", Daily Notifications and Daily Asset Finder.",
  "home_title": "Daily Solutions",
  "hero_h": "Apps and tools that make everyday work easier.",
  "hero_p": "Made by Gabriel Dias Moraes: a recipe notebook for the kitchen, a slime game and editors for Unity developers.",
  "apps": "Apps", "tools": "Unity tools",
  "chef_card": "A recipe notebook with steps, timers, photos, variations and a shopping list. Works offline and has a watch app.",
  "more": "Learn more", "privacy": "Privacy", "info": "More information", "assetstore": "See everything on the Unity Asset Store", "assetpkg": "See it on the Unity Asset Store", "shots_tool": "See it in the editor",
  "notif": "An easy-to-install, easy-to-maintain editor for local push notifications on iOS and Android.",
  "finder": "A Unity Editor tool that finds asset references between assets and GameObjects in a scene, without running Find References on each object.",
  "contact": "Contact", "contact_p": "Questions, suggestions or problems:",
  "chef_title": "ChefLab · Daily Solutions",
  "chef_h": "ChefLab",
  "chef_lead": "Your recipe notebook, made for cooking with messy hands: clear steps, timers that alert you on time, and everything kept on your device, with optional sharing.",
  "soon": "Coming soon to Google Play", "play": "Get it on Google Play", "web": "Open in your browser", "beta": "Join the Android beta",
  "beta_subj": "ChefLab beta (Android)", "beta_body": "I would like to join the ChefLab beta. The email of my Google account (the one on my Android) is: ",
  "platforms": "Android · Wear OS · Web",
  "feat_h": "What it does",
  "feats": [
    ("book", "Structured recipes", "Ingredients by group, scalable yield and steps with timers."),
    ("screen", "Kitchen mode", "A large screen that stays on, with a checklist of ingredients and the steps in view."),
    ("timer", "Timers with alarms", "Several at once, ringing even with the screen off."),
    ("camera", "Dish photos", "From the camera or the gallery, saved with each recipe."),
    ("layers", "Variations", "Similar recipes, like dry shake and reverse dry shake, become tabs on the same page."),
    ("tag", "Techniques", "Type a technique name in a step and the app completes it with the explanation."),
    ("cart", "Shopping list", "Built from your recipes and grouped by store section."),
    ("tag", "Professional mode", "A product catalog with cost and calories, and a technical sheet for each recipe with cost, calories and sale price."),
    ("book", "Notebooks", "Several notebooks, each with its own color and icon."),
    ("share", "Cook together", "Share a notebook with an invite link to whoever cooks with you."),
    ("camera", "Import recipes", "Paste a text or photograph a page of your notebook: the app builds the recipe."),
    ("share", "Share recipes", "Export and import .cheflab files with friends without losing your own."),
  ],
  "watch_h": "On your wrist",
  "watch_p": "On a Wear OS watch: mise en place, steps and timers, with the crown to scroll, a shopping tile and a timers tile. If you use a band without apps, like the Mi Band, ChefLab sends the timer alert to it.",
  "shots_h": "Screens", "shots": ["Phone", "Tablet", "Watch"], "shot_ph": "Screenshot coming soon", "shot_alts": ["Recipe notebook", "Import recipes from text or photo", "Kitchen Mode with timers", "Colorful menu ready to print", "Professional mode: products", "Technical sheet with cost and sale price", "Shopping list on the watch", "Mise en place on the watch", "Current step on the watch", "Timers on the watch"],
  "priv_h": "Privacy first",
  "priv_p": "No ads and no tracking. Your recipes stay on your device; they only leave it if you choose to share a notebook, and an account is optional.",
  "priv_link": "Read the Privacy Policy",
  "pol_title": "Privacy · ChefLab", "pol_h": "Privacy Policy", "pol_sub": "ChefLab · updated on 2026-12-24",
  "pol": [
   ("", "ChefLab is a recipe notebook with timers, developed by Gabriel Dias Moraes (Daily Solutions). Contact: {mail}", None),
   ("What the app does with your data", "ChefLab has no advertising, tracking or usage analytics, and does not sell or pass on your data. Your recipes, photos, shopping list and techniques stay <b>on your device</b> and you can use the whole app without creating an account. They only leave it if you <b>choose to share a notebook</b>, sign in with Google or connect an AI assistant (see below).", None),
   ("Crash logs", "When the app hits an error, it may send a short log to Firebase (Google Cloud): the error message, its code, the browser or device type and, if any, the anonymous session identifier. It is used only to fix bugs and never includes the content of your recipes.", None),
   ("Permissions and what they are for", None, [
     "<b>Camera and photos:</b> only when you choose to take or pick a photo of a dish. The photo stays on your device.",
     "<b>Notifications and exact alarms:</b> to tell you, at the right time, that a kitchen timer has finished, even with the screen off.",
     "<b>Nearby devices (Bluetooth):</b> only to find out whether a fitness band (for example a Mi Band) is connected, so timer alerts can be sent to it. The app does not read data from the band or pair with it.",
     "<b>Files:</b> recipes are exported and imported as <code>.cheflab</code> files only when you ask, using Android's own sharing."]),
   ("Wear OS watch", "If you use the watch app, the recipe in progress and the shopping list move between your phone and your watch through the Google Play Services communication service. The data does not leave your own devices.", None),
   ("Sharing and account (optional)", None, [
     "<b>Shared notebooks:</b> when you share a notebook by invite link or code, the recipe text and the notebook details (name, color, icon) are stored in Firebase, a Google (Google Cloud) service, to sync between people. Anyone who joins the notebook sees that content and the name (and email, if any) of the participants. Photos are not uploaded.",
     "<b>Anonymous identifier:</b> when you share a notebook, the app creates an anonymous identifier to know who owns the notebook and who takes part. It is used only for the app to work, not to track you, and it is not linked to your name or email. If you prefer, you can sign in with your Google account (name and email) to keep your notebooks in the cloud and recover them on another device. The account is optional: without it, and without sharing, nothing leaves your device.",
     "<b>Notifications (push):</b> if you turn on alerts for shared notebooks, the app stores a notification token for your device, tied to the anonymous identifier, and uses Firebase (Google) messaging to deliver the alert. It is used only to tell you a shared notebook changed.",
     "<b>Stopping and deleting:</b> the owner can stop sharing or delete the notebook, which removes it from the cloud; participants can leave, and everyone keeps the copy on their own device. In Settings you can delete your account and its cloud data.",
     "<b>.cheflab file:</b> you can also export and send a file to someone. The recipient sees what you sent."]),
   ("AI assistant connector (optional)", None, [
     "If you connect ChefLab to an AI assistant such as Claude, ChatGPT or Gemini (see <a href=\"../connector/\">how it works</a>), requests go through our server (mcp-cheflab.duckdns.org). It receives what you asked from the assistant and reads or writes your recipes, categories, products and technical sheets in Firebase, with the same permissions you have in the app. It keeps no copy of your recipes.",
     "The server only stores the connection tokens (hashed, tied to your Firebase identifier; access tokens last 1 hour and refresh tokens 30 days, and are deleted when they expire) and the name and redirect address of the assistant that registered.",
     "To fix errors, the server logs each authorization step (date, assistant, redirect address and browser type), never recipe content or tokens. These logs are used only for troubleshooting and are not shared.",
     "What the assistant receives is governed by its own privacy policy. To disconnect, remove ChefLab from the assistant's connectors; to delete everything, delete your account in Settings in the app."]),
   ("Deleting your data", "Uninstalling the app deletes everything it stored. You can also delete recipes, photos and items inside the app.", None),
   ("Children", "The app is not directed to children.", None),
   ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None),
  ],

  "game_card": "A roguelite where you breed generations of slimes that try to cross villages full of towers and defenders. Free, no ads.",
  "game_title": f"{GAME} · Daily Solutions",
  "game_lead": "You don't control the towers: you control how your troop evolves. Breed generations of slimes, choose who passes on their genes and cross defended villages. Free, no ads.",
  "game_feats": [
    ("layers", "Real evolution", "A genetic algorithm: each generation you pick the selection criterion, and the offspring are born from the survivors."),
    ("tag", "Mutations and items", "One mutation card per generation, plus items for each class."),
    ("share", "Classes and fusions", "Class is a gene. There are class fusions and hidden recipes."),
    ("screen", "Roguelite", "Three regions with a path map, villages generated for each run, elites, encounters and bosses. Normal or quick runs."),
    ("lock", "Villages that fight back", "Several kinds of towers, defenders and a village that adapts to your troop."),
    ("book", "Between runs", "DNA, Lab, bestiary, founders, challenges, alert levels and endless mode."),
    ("camera", "Know your troop", "A sheet for every slime, grades, color rules and a run diary."),
    ("watch", "Offline, on phone and tablet", "No internet needed. Play in portrait or landscape. The game is currently in Portuguese only."),
  ],
  "game_shot_alts": ["Slimes crossing a village with cannons", "End of a generation: picking a mutation and who passes on genes", "Region map with the next stops"],
  "game_priv_p": "No ads, no account and no tracking. The game does not connect to the internet and your progress is saved on your device.",
  "game_pol_title": f"Privacy · {GAME}", "game_pol_sub": f"{GAME} · updated on 2027-01-02",
  "game_pol": [
   ("", f"{GAME} is an Android game where you breed generations of slimes, developed by Gabriel Dias Moraes (Daily Solutions). Contact: {{mail}}", None),
   ("What the game does with your data", "The game <b>does not collect, send or share</b> personal data. It has no account, advertising, purchases, tracking or analytics, and does not request permission to access the internet.", None),
   ("What is saved on your device", "Settings, progress (DNA, upgrades, bestiary, founders and challenges) and the run in progress are kept in files in the app's private storage, on your device.", None),
   ("Permissions", None, ["<b>Vibration:</b> to vibrate on taps and rewards. You can turn it off in the game settings."]),
   ("Android backup and diagnostics", "If Android backup is on, the system may copy the game's files to your Google account or to a new device. That copy is controlled by you and Google; we have no access to it. Depending on your device settings, Android and Google Play may also send crash and performance reports, which Google may show to the developer.", None),
   ("Deleting your data", "Uninstalling the game or clearing its data in Android settings deletes the files on the device. If there is a copy in Google backup, it may be restored on a new install; delete it in your account's backup settings.", None),
   ("Children", "The game is not directed to children.", None),
   ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None),
  ],

  "req": "Requirements", "howto": "How to use", "code": "In code", "editor": "In the editor",
  "tool_priv": "Privacy Policy", "back_home": "Back to all projects", "back_all": "All projects", "back_home_nav": "Home",
  "tools_pages": {
   "notif": {"slug": "daily-notifications", "title": "Daily Notifications · Daily Solutions", "h": "Daily Notifications",
     "lead": "An easy-to-install, easy-to-use plugin for local push notifications on iOS and Android, with easy notification maintenance through asset bundles.",
     "req": ["Unity 2018.3 or above", "Android 4.4+ (API 19)", "iOS 10.0+"],
     "code_intro": "First, initialize the plugin by passing the <code>DaysNotificationConfigurationItem</code> object, which can be created manually or loaded through Addressables.",
     "code_manual": "Manually:", "code_addr": "Addressables:",
     "code_post": "You can post the notification using its key, or by creating its data at runtime.",
     "code_key": "With a key:", "code_rt": "Creating and posting it at runtime:",
     "code_more": "For more information, check the sample in the package.",
     "ed_android": "For <b>Android</b> notifications only, first create the channel configuration:",
     "ed_android_steps": [
       "Open the menu <code>Daily Solutions/Daily Notifications/Android Channel Configuration</code>.",
       "Click <b>Add New</b> to create a channel configuration.",
       "Set the <b>Channel ID</b>, used to access the channel at runtime. The user can't see it.",
       "Set the <b>Channel Name</b>, which the user can see.",
       "Set the <b>Channel Description</b>, which the user can see.",
       "Set the <b>Importance Level</b>, so Android notifies your player with the right importance (see <a href=\"https://developer.android.com/guide/topics/ui/notifiers/notifications#importance\">this link</a>).",
       "Use the <b>Extra Values</b> to make your notification unique."],
     "ed_notif": "Then create the notification configuration:",
     "ed_notif_steps": [
       "Open the menu <code>Daily Solutions/Daily Notifications/Notification Editor</code>.",
       "Click <b>Add New</b> to create a notification configuration.",
       "Set the <b>NotificationKey</b>, to access the configuration at runtime.",
       "If you want an identifier, enable <b>Has Identifier?</b> and set its value.",
       "Set the <b>Notification Title</b>, which appears as the title for your user.",
       "Set the <b>Notification Desc</b>, which appears as the description for your user.",
       "Set the <b>Notification Subtitle</b> (iOS only), shown as a subtitle.",
       "Set the <b>Fire Time</b>: how many seconds after the post the notification triggers. To trigger at a specific hour and minute, enable <b>Use Absolute Time</b>.",
       "<b>Small Icon</b> and <b>Large Icon</b> are the icons shown in the notification.",
       "Use the <b>Notification Style</b> (Android only) to switch between a normal notification and Big Text Style.",
       "On Android, set the <b>Channel ID</b> of the channel the notification will be posted to."]},
   "finder": {"slug": "daily-asset-finder", "title": "Daily Asset Finder · Daily Solutions", "h": "Daily Asset Finder",
     "lead": "A Unity Editor tool that finds asset references between all other assets and the GameObjects in the scene, without running Find References on each object.",
     "req": ["Unity 2018.1 or above"],
     "why": "It is very useful with <a href=\"https://unity.com/how-to/architect-game-code-scriptable-objects\">Scriptable Object Architecture</a>, because it becomes easy to find the references to each Scriptable Object in the project and in the hierarchy of the current scene. It works with every type of asset, not only Scriptable Objects.",
     "steps": [
       "For project references, first cache the references of all assets. This may take a while, so version the <code>CacheReferece.asset</code> file when it is done. Use the menu <code>Tools/Daily Solutions/Daily Asset Finder/Cache References</code> and wait for it to finish. (In the future, you will be able to cache a single file or a folder recursively.)",
       "Select your asset in the Project window: indicators appear in the Project window and also in the Hierarchy window.",
       "The <b>red left arrow</b> indicates that the item references the selected asset; the <b>red down arrow</b> indicates that the GameObject is the parent of a GameObject that references the selected asset.",
       "<b>Game Refs</b> opens a list of all GameObjects that reference the asset; <b>Proj. Refs</b> opens a list of all project assets that reference it. Click each button to see where the item is."]},
  },
  "gpol": {
   "title": "Privacy · Daily Solutions", "h": "Daily Solutions Privacy Policy", "sub": "Account and website · updated on 2026-11-27",
   "apps_h": "Policies by app and tool", "apps_p": "Each app and tool has its own policy, on the project page.", "apps_link": "See the projects",
   "sections": [
    ("", "Daily Solutions is the name under which Gabriel Dias Moraes publishes apps and tools. Contact: {mail}", None),
    ("Data we collect", "Through the Daily Solutions account and this website, we <b>do not collect personal data</b>. We use no cookies, advertising, tracking or analytics. If you write to the contact email, we use your email address and message only to reply, and we do not share them.", None),
    ("Website hosting", "The site is served by GitHub Pages. GitHub may log technical access data, such as the IP address, under its own privacy policy. We have no access to those logs.", None),
    ("Stores and third parties", "Purchases and downloads happen on Google Play or the Unity Asset Store, which handle payment and account data under their own policies. We do not receive payment data.", None),
    ("Children", "Our apps and website are not directed to children.", None),
    ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None)]},
  "tpol": {
   "notif": {"title": "Privacy · Daily Notifications", "h": "Privacy Policy", "sub": "Daily Notifications · updated on 2026-11-27",
    "sections": [
     ("", "Daily Notifications is a Unity plugin for local push notifications, developed by Gabriel Dias Moraes (Daily Solutions). Contact: {mail}", None),
     ("What the plugin does with data", "The plugin <b>does not collect, send or share</b> personal data, and does not connect to any developer server. Notifications are local: they are scheduled and shown by the device itself.", None),
     ("For game developers", "The plugin runs inside your game. The notification title and text are whatever you configure, and they stay on the player's device. If your game collects data by other means, your game's privacy policy is your responsibility.", None),
     ("Permissions", "On recent Android versions, the system asks the player for notification permission; the player can deny it or change it in the device settings.", None),
     ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None)]},
   "finder": {"title": "Privacy · Daily Asset Finder", "h": "Privacy Policy", "sub": "Daily Asset Finder · updated on 2026-11-27",
    "sections": [
     ("", "Daily Asset Finder is a Unity Editor tool, developed by Gabriel Dias Moraes (Daily Solutions). Contact: {mail}", None),
     ("What the tool does with data", "The tool <b>does not collect, send or share</b> personal data, and does not connect to the internet. It only reads your project's assets inside the Unity Editor and keeps the reference cache in your own project (the <code>CacheReferece.asset</code> file).", None),
     ("Game builds", "It is an editor tool: it is not part of the game you publish.", None),
     ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None)]},
  },
  "del_title": "Delete account and data · ChefLab", "del_h": "Delete account and data", "del_sub": "ChefLab · Daily Solutions · updated on 2026-12-09",
  "del": [
   ("", "ChefLab does not require an account: you can use the whole app without signing in. A Google account is optional and is used to share notebooks and keep them in the cloud. This page explains how to ask for your account and the data the app keeps in the cloud to be deleted.", None),
   ("How to delete in the app", None, [
     "Open ChefLab and go to <b>Settings</b>.",
     "Under <b>Account</b>, tap <b>Delete account</b> (\"Excluir conta\" in Portuguese).",
     "Confirm. The app asks you to sign in with Google again to make sure it is you."]),
   ("What is deleted", None, [
     "Notebooks you own and shared are deleted from the cloud, for everyone taking part.",
     "You leave the notebooks owned by other people.",
     "Your account and participant information (name and email) stored in the cloud, the notification (push) token and the anonymous identifier linked to them."]),
   ("What stays", "The copies of notebooks on your device stay there. To remove them, delete the notebooks in the app or uninstall ChefLab.", None),
   ("Deleting only some data", "Without deleting the account, you can delete or stop sharing a notebook (the owner) or leave it (a participant). That removes the notebook from the cloud or removes you from it.", None),
   ("Cannot open the app", "If you cannot open the app, write to {mail} with the email of your Google account and ask for deletion. We will reply to confirm.", None),
  ],
  "nav_sup": "Support", "conn_link_h": "In your AI assistant", "conn_link_p": "Connect ChefLab to Claude, ChatGPT or Gemini and manage your recipes from the chat.", "conn_link": "How to connect",
  "conn_title": "AI assistant connector · ChefLab", "conn_h": "ChefLab in your assistant", "conn_sub": "Your recipe notebook, right in the chat.",
  "conn_desc": "ChefLab connector for Claude, ChatGPT and Gemini: search, create and edit recipes and technical sheets from the chat.",
  "conn": [
   ("", "The ChefLab connector lets Claude, ChatGPT and Gemini read and write your recipe notebooks: what you ask in the chat shows up in the app, on your phone, tablet and watch.", None),
   ("Before you connect", None, [
     "Use ChefLab on Android or at <a href=\"https://cheflab.web.app\">cheflab.web.app</a> and sign in with Google (<b>Settings › Account</b>). The assistant only sees notebooks stored in the cloud: yours after sign-in, and those shared with you. Recipes kept only on your device don't show up.",
     "Connector URL: <code>https://mcp-cheflab.duckdns.org/mcp</code>"]),
   ("Connect", None, [
     "<b>Claude:</b> open <a href=\"https://claude.ai/directory/connectors/cheflab\">ChefLab in the Claude directory</a> and tap <b>Connect</b>, or search for ChefLab in <b>Settings › Connectors › Browse connectors</b>.",
     "<b>Other assistants:</b> find ChefLab in the connectors or apps list. If it is not there yet, add a custom connector with the URL above.",
     "In the ChefLab window that opens, tap <b>Entrar com Google e autorizar</b> (Sign in with Google and authorize). Check the assistant's name and the site you will return to.",
     "Go back to the chat and ask, for example: “which recipes in my notebook use ginger?”"]),
   ("What the assistant can do", None, [
     "<b>Read:</b> notebooks, categories, full recipes, your product list and technical sheets.",
     "<b>Create and change:</b> recipes, variations, sub-recipes, categories, products and technical-sheet settings (margin, price, portions).",
     "<b>It cannot:</b> delete anything, see or send photos, or see recipes kept only on your device.",
     "In shared notebooks it follows your role: owners and editors can write, viewers can only read. What it writes is visible to everyone in the notebook."]),
   ("Example prompts", None, [
     "Save this tomato sauce recipe in my Basics notebook.",
     "Build the ingredient list for the lasagna for 12 people.",
     "What does one portion of the mushroom risotto cost and what should I charge for a 70% margin?",
     "Create a reverse dry shake variation of the Whisky Sour."]),
   ("Tools", "Read: <code>guide</code>, <code>list_notebooks</code>, <code>search_recipes</code>, <code>get_recipe</code>, <code>list_categories</code>, <code>list_products</code>, <code>get_ficha</code>, <code>expand_recipe_ingredients</code>. Write: <code>create_recipe</code>, <code>update_recipe</code>, <code>create_category</code>, <code>rename_category</code>, <code>upsert_product</code>, <code>set_ficha</code>.", None),
   ("Disconnect", "Remove ChefLab from your assistant's connectors. Access uses a token valid for 1 hour and a refresh token that expires in 30 days. To delete your account and cloud data, use Settings in the app.", None),
   ("Privacy and help", "<a href=\"../privacy/\">Privacy policy</a> · <a href=\"../terms/\">Terms of use</a> · <a href=\"../support/\">Support</a>", None),
  ],
  "sup_title": "Support · ChefLab", "sup_h": "Support", "sup_sub": "ChefLab · Daily Solutions",
  "sup": [
   ("", "Email {mail} with “ChefLab” in the subject. For the connector, tell us which assistant you use (Claude, ChatGPT or Gemini), what you asked and any error message.", None),
   ("Common connector problems", None, [
     "<b>“Este pedido venceu ou não existe” (request expired):</b> the authorization window lasts 10 minutes. Go back to your assistant and connect again.",
     "<b>“É preciso uma conta Google” (Google account required):</b> the connector only works with Google sign-in. Sign in with Google in the app and try again.",
     "<b>My recipes don't show up:</b> the assistant only sees notebooks stored in the cloud. Sign in with Google in the app (Settings › Account) and open the app once to sync.",
     "<b>“Permission denied”:</b> you are a viewer in that notebook. Ask the owner to make you an editor.",
     "<b>The assistant saved something wrong:</b> fix it in the app. The connector never deletes recipes."]),
   ("How to connect", "Step by step and what the assistant can do: <a href=\"../connector/\">ChefLab in your assistant</a>.", None),
   ("Disconnect and delete data", "Remove ChefLab from your assistant's connectors. To delete your account and cloud data, use Settings in the app, see <a href=\"../delete-account/\">Delete account and data</a> or email us.", None),
   ("Security issues", "If you find a security issue, email the same address with “Security” in the subject. Please don't publish details before we reply.", None),
  ],
  "terms_title": "Terms of use · ChefLab", "terms_h": "Terms of use", "terms_sub": "ChefLab · effective 2026-12-24",
  "terms": [
   ("", "These terms apply to the ChefLab app (Android, web and watch) and to the ChefLab connector for AI assistants. ChefLab is provided by Daily Solutions (Gomes Dias Moraes Ltda, CNPJ 59.437.478/0001-26, Curitiba, Brazil). By using the app or the connector you agree to these terms and to the <a href=\"../privacy/\">privacy policy</a>. If the Portuguese and English versions differ, the Portuguese version prevails.", None),
   ("Your recipes are yours", "You keep the content you create or import. You only allow us to store and sync it so the app and the connector work, and to show it to people you share a notebook with.", None),
   ("Account and shared notebooks", "The app works without an account. Sharing notebooks, cloud storage and the connector require sign-in (the connector requires a Google account). You are responsible for access to your account. Owners and editors of a shared notebook can change its recipes, including through a connected assistant.", None),
   ("AI assistant connector", "Claude, ChatGPT, Gemini and other assistants are third-party services with their own terms and policies. When you connect one, it reads and writes your notebooks based on what you ask. AI answers can be wrong: check quantities, times, temperatures, allergens, costs and prices before cooking, serving or selling. You can disconnect at any time in the assistant's settings.", None),
   ("Acceptable use", "Don't use ChefLab to break the law or others' rights, to send malicious content, or to try to access other users' data or overload the service. We may limit or suspend access for anyone who does.", None),
   ("Availability and liability", "We do our best to keep the app and the connector running, but they may fail or be unavailable, and features may change or end. To the extent permitted by law, ChefLab is provided as is and we are not liable for indirect losses from its use. This does not limit your rights as a consumer under the law.", None),
   ("Ending", "You can stop using ChefLab at any time and delete your account and cloud data in Settings in the app.", None),
   ("Changes and governing law", "If these terms change, the new version appears on this page with its date. Brazilian law applies. Questions: {mail}.", None),
  ],
  "nf_title": "Page not found", "nf_p": "That address does not exist.", "nf_back": "Back to home",
  "footer": "Gomes Dias Moraes Ltda · CNPJ 59.437.478/0001-26 · Curitiba, Brazil",
 },
}

CHEF_ICON = '<svg class="app-ico" viewBox="0 0 64 64" role="img" aria-label="ChefLab"><rect width="64" height="64" rx="14" fill="#C84B28"/><path d="M20 30a8 8 0 0 1 2-15 10 10 0 0 1 20 0 8 8 0 0 1 2 15v14a3 3 0 0 1-3 3H23a3 3 0 0 1-3-3z" fill="#fff"/><path d="M26 34v10m6-10v10m6-10v10" stroke="#C84B28" stroke-width="3" stroke-linecap="round"/></svg>'

FAV = {"daily-notifications": "dn/favicon.png", "daily-asset-finder": "daf/favicon.png", "chefLab": "chef-favicon.svg", GAME_SLUG: "slimegeration/favicon.png"}

def page(lang, slug, title, body, nav, desc=None, nofollow=False):
    t = L[lang]; o = L[t["other"]]
    depth = (1 if t["prefix"] else 0) + (slug.count("/") + 1 if slug else 0)
    root = "../" * depth
    fav = next((v for k, v in FAV.items() if slug.startswith(k)), "icon-64.png")
    fav_type = "image/svg+xml" if fav.endswith(".svg") else "image/png"
    def href(l, s): return root + L[l]["prefix"] + (s + "/" if s else "")
    # botão de voltar: projeto -> início; política de um projeto -> página do projeto; política geral -> início
    names = {"chefLab": "ChefLab", "daily-notifications": "Daily Notifications", "daily-asset-finder": "Daily Asset Finder", GAME_SLUG: GAME}
    top = slug.split("/")[0]
    if slug in names: tgt, lab = "", t["back_all"]
    elif top in names and slug.split("/", 1)[-1] in ("privacy", "connector", "support", "terms"): tgt, lab = top, names[top]
    elif slug == "privacy": tgt, lab = "", t["back_home_nav"]
    else: tgt = None
    back = "" if tgt is None else f'<div class="wrap back{" policy" if "/" in slug or slug == "privacy" else ""}"><a href="{href(lang, tgt)}"><span aria-hidden="true">←</span> {lab}</a></div>\n'
    pt_url = BASE + L["pt"]["prefix"] + (slug + "/" if slug else "")
    en_url = BASE + L["en"]["prefix"] + (slug + "/" if slug else "")
    cur = lambda k: ' aria-current="page"' if nav == k else ""
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc or t["meta_desc"]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc or t["meta_desc"]}">
<meta property="og:type" content="website">
<link rel="icon" href="{root}assets/{fav}?v=4" type="{fav_type}">
<link rel="alternate" hreflang="pt-BR" href="{pt_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{pt_url}">
<link rel="stylesheet" href="{root}styles.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="site"><div class="wrap">
  <a class="brand" href="{href(lang, "")}"><img class="logo" src="{root}assets/logo.webp" width="28" height="28" alt=""><span>Daily Solutions</span></a>
  <nav aria-label="Menu">
    <a href="{href(lang, "")}"{cur("home")}>{t["nav"]["home"]}</a>
    <a href="{href(lang, "chefLab")}"{cur("chef")}>{t["nav"]["chef"]}</a>
    <a href="{href(lang, GAME_SLUG)}"{cur("game")}>{t["nav"]["game"]}</a>
    <a href="{href(lang, "privacy")}"{cur("priv")}>{t["nav"]["priv"]}</a>
    <a class="lang" href="{href(t["other"], slug)}" hreflang="{o["lang"]}" lang="{o["lang"]}">{t["switch"]}</a>
  </nav>
</div></header>
<main id="main">
{back}{body}
</main>
<footer class="site"><div class="wrap">
  <span>© 2026 Daily Solutions · {t["footer"]}</span>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
</div></footer>
</body>
</html>
'''

def home(lang):
    t = L[lang]; r = "../" * (1 if t["prefix"] else 0)
    chef = r + t["prefix"] + "chefLab/"; priv = r + t["prefix"] + "privacy/"
    chef = "chefLab/"; priv = "chefLab/privacy/"   # relativo à própria página inicial
    tp = t["tools_pages"]
    return f'''<section class="hero"><div class="wrap">
  <h1>{t["hero_h"]}</h1>
  <p class="lead">{t["hero_p"]}</p>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["apps"]}</h2>
  <div class="grid">
    <article class="card app">
      {CHEF_ICON}
      <div class="stack">
        <span class="tag">{t["platforms"]}</span>
        <h3>ChefLab</h3>
        <p>{t["chef_card"]}</p>
        <div class="links"><a href="{chef}">{t["more"]}</a><a href="{priv}">{t["privacy"]}</a></div>
      </div>
    </article>
    <article class="card app">
      <img class="app-ico" src="{"../" if lang == "en" else ""}assets/slimegeration/icon.webp" width="64" height="64" alt="">
      <div class="stack">
        <span class="tag">Android</span>
        <h3>{GAME}</h3>
        <p>{t["game_card"]}</p>
        <div class="links"><a href="{GAME_SLUG}/">{t["more"]}</a><a href="{GAME_SLUG}/privacy/">{t["privacy"]}</a></div>
      </div>
    </article>
  </div>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>{t["tools"]}</h2>
  <div class="grid">
    <article class="card app"><img class="app-ico" src="{"../" if lang == "en" else ""}assets/dn/icon.webp" width="64" height="64" alt="">
      <div class="stack"><h3>Daily Notifications</h3><p>{t["notif"]}</p>
      <div class="links"><a href="{tp["notif"]["slug"]}/">{t["info"]}</a><a href="{tp["notif"]["slug"]}/privacy/">{t["privacy"]}</a></div></div></article>
    <article class="card app"><img class="app-ico" src="{"../" if lang == "en" else ""}assets/daf/icon.webp" width="64" height="64" alt="">
      <div class="stack"><h3>Daily Asset Finder</h3><p>{t["finder"]}</p>
      <div class="links"><a href="{tp["finder"]["slug"]}/">{t["info"]}</a><a href="{tp["finder"]["slug"]}/privacy/">{t["privacy"]}</a></div></div></article>
  </div>
  <p class="after"><a href="https://assetstore.unity.com/publishers/52635">{t["assetstore"]}</a></p>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>{t["contact"]}</h2>
  <p>{t["contact_p"]} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>'''

def chef(lang):
    t = L[lang]
    feats = "".join(f'<li class="feat">{icon(i)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in t["feats"])
    base = "../assets/chef/" if lang == "pt" else "../../assets/chef/"
    def row(pre, ids, w, h, alts):
        return "".join(f'<img src="{base}{lang}-{pre}-{i}.webp" width="{w}" height="{h}" loading="lazy" alt="{a}">' for i, a in zip(ids, alts))
    alts = t["shot_alts"]
    shots = (f'<h3>{t["shots"][0]}</h3><div class="shotrow">{row("phone", [1, 2, 3, 4, 5, 6], 270, 480, alts[:6])}</div>'
             f'<h3>{t["shots"][1]}</h3><div class="shotrow">{row("tablet-10in", [1, 4, 6], 480, 300, [alts[0], alts[3], alts[5]])}</div>'
             f'<h3>{t["shots"][2]}</h3><div class="shotrow">{row("wear", [1, 2, 3, 4], 220, 220, alts[6:10])}</div>')
    play = f'<a class="btn" href="{STORE}">{t["play"]}</a>' if STORE else f'<span class="btn off" aria-disabled="true">{t["soon"]}</span>'
    q = urllib.parse.quote
    beta = "" if STORE else f'<a class="btn alt" href="mailto:{EMAIL}?subject={q(t["beta_subj"])}&amp;body={q(t["beta_body"])}">{t["beta"]}</a>'
    cta = f'<a class="btn" href="{WEB}">{t["web"]}</a>{beta}{play}'
    return f'''<section class="hero app-hero"><div class="wrap">
  {CHEF_ICON}
  <h1>{t["chef_h"]}</h1>
  <p class="lead">{t["chef_lead"]}</p>
  <div class="cta">{cta}<span class="tag">{t["platforms"]}</span></div>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["feat_h"]}</h2>
  <ul class="feats">{feats}</ul>
</div></section>
<section class="block alt"><div class="wrap two">
  <div><h2>{t["watch_h"]}</h2><p>{t["watch_p"]}</p></div>
  <div class="watch" aria-hidden="true">{icon("watch")}</div>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["shots_h"]}</h2>
  <div class="shotgal">{shots}</div>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["conn_link_h"]}</h2><p>{t["conn_link_p"]}</p><p><a href="connector/">{t["conn_link"]}</a> · <a href="support/">{t["nav_sup"]}</a></p>
</div></section>
<section class="block alt"><div class="wrap two">
  <div><h2>{t["priv_h"]}</h2><p>{t["priv_p"]}</p><p><a href="privacy/">{t["priv_link"]}</a></p></div>
  <div class="watch" aria-hidden="true">{icon("lock")}</div>
</div></section>'''

def game(lang):
    t = L[lang]
    base = "../" * (2 if lang == "en" else 1) + "assets/slimegeration/"
    feats = "".join(f'<li class="feat">{icon(i)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in t["game_feats"])
    shots = "".join(f'<img src="{base}shot-{i}.webp" width="480" height="270" loading="lazy" alt="{a}">' for i, a in enumerate(t["game_shot_alts"], 1))
    play = f'<a class="btn" href="{GAME_STORE}">{t["play"]}</a>' if GAME_STORE else f'<span class="btn off" aria-disabled="true">{t["soon"]}</span>'
    return f'''<section class="hero app-hero"><div class="wrap">
  <img class="app-ico" src="{base}icon.webp" width="84" height="84" alt="">
  <h1>{GAME}</h1>
  <p class="lead">{t["game_lead"]}</p>
  <div class="cta">{play}<span class="tag">Android</span></div>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["feat_h"]}</h2>
  <ul class="feats">{feats}</ul>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>{t["shots_h"]}</h2>
  <div class="shotgal"><div class="shotrow">{shots}</div></div>
</div></section>
<section class="block"><div class="wrap two">
  <div><h2>{t["priv_h"]}</h2><p>{t["game_priv_p"]}</p><p><a href="privacy/">{t["priv_link"]}</a></p></div>
  <div class="watch" aria-hidden="true">{icon("lock")}</div>
</div></section>'''

def game_policy(lang):
    t = L[lang]; return policy(lang, t["pol_h"], t["game_pol_sub"], t["game_pol"])

def policy(lang, h, sub, sections, extra=""):
    out = [f'<section class="block policy"><div class="wrap"><h1>{h}</h1><p class="lead">{sub}</p>']
    for hd, p, items in sections:
        if hd: out.append(f"<h2>{hd}</h2>")
        if p: out.append(f'<p>{p.format(mail=f"<a href=\"mailto:{EMAIL}\">{EMAIL}</a>")}</p>')
        if items: out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
    out.append(extra + "</div></section>")
    return "\n".join(out)

def del_page(lang):
    t = L[lang]; return policy(lang, t["del_h"], t["del_sub"], t["del"])

def conn_page(lang):
    t = L[lang]; return policy(lang, t["conn_h"], t["conn_sub"], t["conn"])

def sup_page(lang):
    t = L[lang]; return policy(lang, t["sup_h"], t["sup_sub"], t["sup"])

def terms_page(lang):
    t = L[lang]; return policy(lang, t["terms_h"], t["terms_sub"], t["terms"])

def chef_policy(lang):
    t = L[lang]; return policy(lang, t["pol_h"], t["pol_sub"], t["pol"])

def general_policy(lang):
    g = L[lang]["gpol"]
    extra = f'<h2>{g["apps_h"]}</h2><p>{g["apps_p"]} <a href="../">{g["apps_link"]}</a></p>'
    return policy(lang, g["h"], g["sub"], g["sections"], extra)

def tool_policy(lang, k):
    p = L[lang]["tpol"][k]; return policy(lang, p["h"], p["sub"], p["sections"])

CODE_INIT = "DaysNotificationManager.Initialize(new DaysNotificationConfigurationItem());"
CODE_ADDR = """Addressables.UpdateCatalogs();
Addressables.LoadAssetsAsync<DaysNotificationConfigurationItem>("PathForAsset/AssetName.asset",
    delegate (DaysNotificationConfigurationItem item)
    {
        DaysNotificationManager.Initialize(item);
    });"""
CODE_KEY = 'DaysNotificationManager.PostNotification("KEY_VALUE");'
CODE_RT = """NotificationData data = new NotificationData
{
    NotificationTitle = "Notification Title",
    NotificationDesc = "Notification Desc",
    FireTime = 20, // seconds to trigger, or the hour when UseAbsoluteTime is true
    UseAbsoluteTime = false, // true = absolute time, false = seconds to trigger
    ExtraTime = 0, // minutes for the absolute time
    SmallIcon = "small_icon_name", // without the .png or .jpeg
    LargeIcon = "large_icon_name",
    ChannelID = "Android Notification Channel"
};
DaysNotificationManager.PostNotification(data);"""
def code(c): return "<pre><code>" + c.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + "</code></pre>"
def ol(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

ASSET_PKG = {"notif": "189874", "finder": "215380"}

SHOTS = {
 "notif": {"dir": "dn", "pt": ["Editor de notificações: título, texto, horário, ícones e canal de cada notificação.", "Configuração dos canais do Android: importância, luzes, vibração e emblema.", "Sample do pacote para testar o envio por chave ou por dados."],
           "en": ["Notification editor: title, text, time, icons and channel for each notification.", "Android channel configuration: importance, lights, vibration and badge.", "Package sample to test sending by key or by data."]},
 "finder": {"dir": "daf", "pt": ["Encontra as referências do asset selecionado no projeto e na cena.", "Janelas Game Refs e Project Refs listam os resultados e levam até eles.", "As referências ficam em cache, sem precisar buscar de novo."],
            "en": ["Finds the references of the selected asset in the project and in the scene.", "Game Refs and Project Refs windows list the results and jump to them.", "References are cached, so there is no need to search again."]},
}

def gallery(lang, k):
    t = L[lang]; sh = SHOTS[k]; up = "../" * (2 if lang == "en" else 1)
    figs = "".join(f'<figure class="gal"><img src="{up}assets/{sh["dir"]}/{i}.webp" width="1201" height="648" alt="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>'
                   for i, c in enumerate(sh[lang], 1))
    return f'<section class="block alt"><div class="wrap"><h2>{t["shots_tool"]}</h2><div class="gals">{figs}</div></div></section>'

def tool(lang, k):
    t = L[lang]; d = t["tools_pages"][k]
    reqs = "<ul>" + "".join(f"<li>{r}</li>" for r in d["req"]) + "</ul>"
    if k == "notif":
        how = (f'<h3>{t["code"]}</h3><p>{d["code_intro"]}</p><p>{d["code_manual"]}</p>{code(CODE_INIT)}<p>{d["code_addr"]}</p>{code(CODE_ADDR)}'
               f'<p>{d["code_post"]}</p><p>{d["code_key"]}</p>{code(CODE_KEY)}<p>{d["code_rt"]}</p>{code(CODE_RT)}<p>{d["code_more"]}</p>'
               f'<h3>{t["editor"]}</h3><p>{d["ed_android"]}</p>{ol(d["ed_android_steps"])}<p>{d["ed_notif"]}</p>{ol(d["ed_notif_steps"])}')
    else:
        how = f'<p>{d["why"]}</p>{ol(d["steps"])}'
    return f'''<section class="hero app-hero"><div class="wrap">
  <img class="app-ico" src="{"../" * (2 if lang == "en" else 1)}assets/{SHOTS[k]["dir"]}/icon.webp" width="84" height="84" alt="">
  <h1>{d["h"]}</h1>
  <p class="lead">{d["lead"]}</p>
  <div class="cta"><a class="btn" href="https://assetstore.unity.com/packages/package/{ASSET_PKG[k]}">{t["assetpkg"]}</a><a href="privacy/">{t["tool_priv"]}</a></div>
</div></section>
{gallery(lang, k)}
<section class="block"><div class="wrap policy">
  <h2>{t["req"]}</h2>{reqs}
  <h2>{t["howto"]}</h2>{how}
  <p class="after"><a href="../">{t["back_home"]}</a></p>
</div></section>'''

def notfound(lang):
    t = L[lang]
    return f'<section class="hero"><div class="wrap"><h1>{t["nf_title"]}</h1><p class="lead">{t["nf_p"]}</p><p><a class="btn" href="{BASE}{t["prefix"]}">{t["nf_back"]}</a></p></div></section>'

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

if __name__ == "__main__":
    for d in ("chefLab", "privacy", "daily-notifications", "daily-asset-finder", GAME_SLUG, "en"): shutil.rmtree(d, ignore_errors=True)
    urls = []
    for lang in ("pt", "en"):
        t = L[lang]; pre = t["prefix"]
        write(f"{pre}index.html", page(lang, "", t["home_title"], home(lang), "home"))
        write(f"{pre}chefLab/index.html", page(lang, "chefLab", t["chef_title"], chef(lang), "chef", desc=t["chef_lead"]))
        write(f"{pre}privacy/index.html", page(lang, "privacy", t["gpol"]["title"], general_policy(lang), "priv", desc=t["gpol"]["h"]))
        write(f"{pre}chefLab/privacy/index.html", page(lang, "chefLab/privacy", t["pol_title"], chef_policy(lang), "chef"))
        write(f"{pre}chefLab/delete-account/index.html", page(lang, "chefLab/delete-account", t["del_title"], del_page(lang), "chef"))
        write(f"{pre}chefLab/connector/index.html", page(lang, "chefLab/connector", t["conn_title"], conn_page(lang), "chef", desc=t["conn_desc"]))
        write(f"{pre}chefLab/support/index.html", page(lang, "chefLab/support", t["sup_title"], sup_page(lang), "chef"))
        write(f"{pre}chefLab/terms/index.html", page(lang, "chefLab/terms", t["terms_title"], terms_page(lang), "chef"))
        urls += [BASE + pre, BASE + pre + "chefLab/", BASE + pre + "chefLab/privacy/", BASE + pre + "chefLab/delete-account/", BASE + pre + "privacy/",
                 BASE + pre + "chefLab/connector/", BASE + pre + "chefLab/support/", BASE + pre + "chefLab/terms/"]
        write(f"{pre}{GAME_SLUG}/index.html", page(lang, GAME_SLUG, t["game_title"], game(lang), "game", desc=t["game_lead"]))
        write(f"{pre}{GAME_SLUG}/privacy/index.html", page(lang, GAME_SLUG + "/privacy", t["game_pol_title"], game_policy(lang), "game"))
        urls += [BASE + pre + GAME_SLUG + "/", BASE + pre + GAME_SLUG + "/privacy/"]
        for k, d in t["tools_pages"].items():
            sl = d["slug"]
            write(f"{pre}{sl}/index.html", page(lang, sl, d["title"], tool(lang, k), "", desc=d["lead"]))
            write(f"{pre}{sl}/privacy/index.html", page(lang, sl + "/privacy", t["tpol"][k]["title"], tool_policy(lang, k), ""))
            urls += [BASE + pre + sl + "/", BASE + pre + sl + "/privacy/"]
    write("404.html", page("pt", "", "404 · Daily Solutions", notfound("pt"), "").replace('href="assets/', 'href="' + BASE + 'assets/').replace('src="assets/', 'src="' + BASE + 'assets/').replace('href="styles.css"', 'href="' + BASE + 'styles.css"'))
    write("assets/chef-favicon.svg", CHEF_ICON.replace('<svg class="app-ico" ', '<svg xmlns="http://www.w3.org/2000/svg" '))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("gerado:", len(urls), "páginas")
