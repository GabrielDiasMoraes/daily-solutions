#!/usr/bin/env python3
"""Gera o site (PT na raiz, EN em /en/) a partir dos textos abaixo. Uso: python3 build.py
O HTML gerado é versionado: o GitHub Pages só serve os arquivos."""
import os, shutil

BASE = "https://gabrieldiasmoraes.github.io/daily-solutions/"
EMAIL = "contact.dailysolutions@gmail.com"
STORE = None  # endereço da Google Play quando o app for publicado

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
  "nav": {"home": "Início", "chef": "ChefLab", "priv": "Privacidade"},
  "skip": "Ir para o conteúdo", "switch": "Read in English",
  "meta_desc": "Daily Solutions: apps e ferramentas feitos por Gabriel Dias Moraes. ChefLab, Daily Notifications e Daily Asset Finder.",
  "home_title": "Daily Solutions",
  "hero_h": "Apps e ferramentas que facilitam o dia a dia.",
  "hero_p": "Feitos por Gabriel Dias Moraes: um caderno de receitas para a cozinha e editores para quem desenvolve em Unity.",
  "apps": "Apps", "tools": "Ferramentas para Unity",
  "chef_card": "Caderno de receitas com etapas, timers, fotos, variações e lista de compras. Funciona sem internet e tem app para o relógio.",
  "more": "Saiba mais", "privacy": "Privacidade", "info": "Mais informações", "assetstore": "Ver todos na Unity Asset Store",
  "notif": "Editor fácil de instalar e manter para notificações push locais em iOS e Android.",
  "finder": "Ferramenta para o Unity Editor que encontra referências de assets entre assets e GameObjects de uma cena, sem rodar o Find References em cada objeto.",
  "contact": "Contato", "contact_p": "Dúvidas, sugestões ou problemas:",
  "chef_title": "ChefLab · Daily Solutions",
  "chef_h": "ChefLab",
  "chef_lead": "O seu caderno de receitas, feito para cozinhar de mãos sujas: etapas claras, timers que avisam na hora e tudo guardado no seu aparelho.",
  "soon": "Em breve na Google Play", "play": "Disponível na Google Play",
  "platforms": "Android · Wear OS",
  "feat_h": "O que faz",
  "feats": [
    ("book", "Receitas estruturadas", "Ingredientes por grupo, rendimento escalável e etapas com timer."),
    ("screen", "Modo Bancada", "Tela grande e sempre acesa, com os ingredientes marcáveis e os passos à vista."),
    ("timer", "Timers com alarme", "Vários ao mesmo tempo, que tocam mesmo com a tela apagada."),
    ("camera", "Fotos dos pratos", "Pela câmera ou pela galeria, junto de cada receita."),
    ("layers", "Variações", "Receitas parecidas, como dry shake e reverse dry shake, viram abas na mesma página."),
    ("tag", "Técnicas", "Escreva o nome de uma técnica na etapa e o app completa com a explicação."),
    ("cart", "Lista de compras", "Montada a partir das receitas e agrupada por seção do mercado."),
    ("share", "Trocar receitas", "Exporte e importe arquivos .cheflab com amigos, sem perder as suas."),
  ],
  "watch_h": "No pulso",
  "watch_p": "No relógio Wear OS: mise en place, etapas e timers, com a coroa para rolar a lista, tile de compras e tile de timers. Se você usa uma pulseira sem aplicativos, como a Mi Band, o ChefLab manda o aviso de timer para ela.",
  "shots_h": "Telas", "shots": ["Celular", "Tablet", "Relógio"], "shot_ph": "Captura de tela em breve",
  "priv_h": "Privacidade em primeiro lugar",
  "priv_p": "Sem conta, sem anúncios e sem rastreamento. As suas receitas ficam só no seu aparelho.",
  "priv_link": "Ler a Política de Privacidade",
  "pol_title": "Privacidade · ChefLab", "pol_h": "Política de Privacidade", "pol_sub": "ChefLab · atualizada em 27/11/2026",
  "pol": [
   ("", "O ChefLab é um caderno de receitas com timers, desenvolvido por Gabriel Dias Moraes (Daily Solutions). Contato: {mail}", None),
   ("O que o app faz com os seus dados", "O ChefLab <b>não coleta, não envia e não compartilha</b> dados pessoais. Não há conta, anúncios, rastreamento nem ferramentas de análise. As suas receitas, fotos, lista de compras e técnicas ficam <b>somente no seu aparelho</b>. A versão da Play Store não se conecta a servidores do desenvolvedor.", None),
   ("Permissões e para que servem", None, [
     "<b>Câmera e fotos:</b> só quando você escolhe fotografar um prato ou escolher uma foto. A foto fica no seu aparelho.",
     "<b>Notificações e alarmes exatos:</b> para avisar, na hora certa, que um timer de cozinha terminou, mesmo com a tela apagada.",
     "<b>Dispositivos próximos (Bluetooth):</b> somente para saber se uma pulseira (por exemplo, Mi Band) está conectada e, assim, mandar avisos de timer para ela. O app não lê dados da pulseira nem faz pareamento.",
     "<b>Arquivos:</b> receitas são exportadas e importadas em arquivos <code>.cheflab</code> apenas quando você pede, usando o compartilhamento do próprio Android."]),
   ("Relógio Wear OS", "Se você usar o app no relógio, a receita em andamento e a lista de compras passam entre o seu celular e o seu relógio pelo serviço de comunicação do Google Play Services. Os dados não saem dos seus aparelhos.", None),
   ("Compartilhamento", "Só acontece se você exportar e enviar um arquivo <code>.cheflab</code> a outra pessoa. Quem recebe vê o que você enviou.", None),
   ("Apagar os seus dados", "Desinstalar o app apaga tudo o que ele guardou. Você também pode apagar receitas, fotos e itens dentro do app.", None),
   ("Crianças", "O app não é direcionado a crianças.", None),
   ("Mudanças", "Se esta política mudar, a nova versão aparece nesta página, com a data de atualização.", None),
  ],
  "nf_title": "Página não encontrada", "nf_p": "Esse endereço não existe.", "nf_back": "Voltar ao início",
  "footer": "Gabriel Dias Moraes",
 },
 "en": {
  "lang": "en", "name": "English", "other": "pt", "prefix": "en/",
  "nav": {"home": "Home", "chef": "ChefLab", "priv": "Privacy"},
  "skip": "Skip to content", "switch": "Ler em português",
  "meta_desc": "Daily Solutions: apps and tools by Gabriel Dias Moraes. ChefLab, Daily Notifications and Daily Asset Finder.",
  "home_title": "Daily Solutions",
  "hero_h": "Apps and tools that make everyday work easier.",
  "hero_p": "Made by Gabriel Dias Moraes: a recipe notebook for the kitchen and editors for Unity developers.",
  "apps": "Apps", "tools": "Unity tools",
  "chef_card": "A recipe notebook with steps, timers, photos, variations and a shopping list. Works offline and has a watch app.",
  "more": "Learn more", "privacy": "Privacy", "info": "More information", "assetstore": "See everything on the Unity Asset Store",
  "notif": "An easy-to-install, easy-to-maintain editor for local push notifications on iOS and Android.",
  "finder": "A Unity Editor tool that finds asset references between assets and GameObjects in a scene, without running Find References on each object.",
  "contact": "Contact", "contact_p": "Questions, suggestions or problems:",
  "chef_title": "ChefLab · Daily Solutions",
  "chef_h": "ChefLab",
  "chef_lead": "Your recipe notebook, made for cooking with messy hands: clear steps, timers that alert you on time, and everything kept on your device.",
  "soon": "Coming soon to Google Play", "play": "Get it on Google Play",
  "platforms": "Android · Wear OS",
  "feat_h": "What it does",
  "feats": [
    ("book", "Structured recipes", "Ingredients by group, scalable yield and steps with timers."),
    ("screen", "Kitchen mode", "A large screen that stays on, with a checklist of ingredients and the steps in view."),
    ("timer", "Timers with alarms", "Several at once, ringing even with the screen off."),
    ("camera", "Dish photos", "From the camera or the gallery, saved with each recipe."),
    ("layers", "Variations", "Similar recipes, like dry shake and reverse dry shake, become tabs on the same page."),
    ("tag", "Techniques", "Type a technique name in a step and the app completes it with the explanation."),
    ("cart", "Shopping list", "Built from your recipes and grouped by store section."),
    ("share", "Share recipes", "Export and import .cheflab files with friends without losing your own."),
  ],
  "watch_h": "On your wrist",
  "watch_p": "On a Wear OS watch: mise en place, steps and timers, with the crown to scroll, a shopping tile and a timers tile. If you use a band without apps, like the Mi Band, ChefLab sends the timer alert to it.",
  "shots_h": "Screens", "shots": ["Phone", "Tablet", "Watch"], "shot_ph": "Screenshot coming soon",
  "priv_h": "Privacy first",
  "priv_p": "No account, no ads and no tracking. Your recipes stay on your device.",
  "priv_link": "Read the Privacy Policy",
  "pol_title": "Privacy · ChefLab", "pol_h": "Privacy Policy", "pol_sub": "ChefLab · updated on 2026-11-27",
  "pol": [
   ("", "ChefLab is a recipe notebook with timers, developed by Gabriel Dias Moraes (Daily Solutions). Contact: {mail}", None),
   ("What the app does with your data", "ChefLab <b>does not collect, send or share</b> personal data. There is no account, advertising, tracking or analytics. Your recipes, photos, shopping list and techniques stay <b>only on your device</b>. The Google Play version does not connect to any developer server.", None),
   ("Permissions and what they are for", None, [
     "<b>Camera and photos:</b> only when you choose to take or pick a photo of a dish. The photo stays on your device.",
     "<b>Notifications and exact alarms:</b> to tell you, at the right time, that a kitchen timer has finished, even with the screen off.",
     "<b>Nearby devices (Bluetooth):</b> only to find out whether a fitness band (for example a Mi Band) is connected, so timer alerts can be sent to it. The app does not read data from the band or pair with it.",
     "<b>Files:</b> recipes are exported and imported as <code>.cheflab</code> files only when you ask, using Android's own sharing."]),
   ("Wear OS watch", "If you use the watch app, the recipe in progress and the shopping list move between your phone and your watch through the Google Play Services communication service. The data does not leave your own devices.", None),
   ("Sharing", "Only if you export and send a <code>.cheflab</code> file to someone. The recipient sees what you sent.", None),
   ("Deleting your data", "Uninstalling the app deletes everything it stored. You can also delete recipes, photos and items inside the app.", None),
   ("Children", "The app is not directed to children.", None),
   ("Changes", "If this policy changes, the new version will appear on this page with the update date.", None),
  ],
  "nf_title": "Page not found", "nf_p": "That address does not exist.", "nf_back": "Back to home",
  "footer": "Gabriel Dias Moraes",
 },
}

LOGO = '<svg class="logo" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="currentColor"/><text x="16" y="21.5" text-anchor="middle" font-size="14" font-weight="800" font-family="system-ui, sans-serif" fill="var(--bg)">DS</text></svg>'
CHEF_ICON = '<svg class="app-ico" viewBox="0 0 64 64" role="img" aria-label="ChefLab"><rect width="64" height="64" rx="14" fill="#C84B28"/><path d="M20 30a8 8 0 0 1 2-15 10 10 0 0 1 20 0 8 8 0 0 1 2 15v14a3 3 0 0 1-3 3H23a3 3 0 0 1-3-3z" fill="#fff"/><path d="M26 34v10m6-10v10m6-10v10" stroke="#C84B28" stroke-width="3" stroke-linecap="round"/></svg>'
FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#C84B28"/><text x="16" y="21.5" text-anchor="middle" font-size="14" font-weight="800" font-family="system-ui, sans-serif" fill="#fff">DS</text></svg>'

def page(lang, slug, title, body, nav, desc=None, nofollow=False):
    t = L[lang]; o = L[t["other"]]
    depth = (1 if t["prefix"] else 0) + (1 if slug else 0)
    root = "../" * depth
    def href(l, s): return root + L[l]["prefix"] + (s + "/" if s else "")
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
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="alternate" hreflang="pt-BR" href="{pt_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{pt_url}">
<link rel="stylesheet" href="{root}styles.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header class="site"><div class="wrap">
  <a class="brand" href="{href(lang, "")}">{LOGO}<span>Daily Solutions</span></a>
  <nav aria-label="Menu">
    <a href="{href(lang, "")}"{cur("home")}>{t["nav"]["home"]}</a>
    <a href="{href(lang, "chefLab")}"{cur("chef")}>{t["nav"]["chef"]}</a>
    <a href="{href(lang, "privacy")}"{cur("priv")}>{t["nav"]["priv"]}</a>
    <a class="lang" href="{href(t["other"], slug)}" hreflang="{o["lang"]}" lang="{o["lang"]}">{t["switch"]}</a>
  </nav>
</div></header>
<main id="main">
{body}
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
    chef = "chefLab/"; priv = "privacy/"   # relativo à própria página inicial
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
  </div>
</div></section>
<section class="block alt"><div class="wrap">
  <h2>{t["tools"]}</h2>
  <div class="grid">
    <article class="card"><h3>Daily Notifications</h3><p>{t["notif"]}</p>
      <div class="links"><a href="https://sites.google.com/view/daily-solutions/daily-notifications">{t["info"]}</a></div></article>
    <article class="card"><h3>Daily Asset Finder</h3><p>{t["finder"]}</p>
      <div class="links"><a href="https://sites.google.com/view/daily-solutions/daily-asset-finder">{t["info"]}</a></div></article>
  </div>
  <p class="after"><a href="https://assetstore.unity.com/publishers/52635">{t["assetstore"]}</a></p>
</div></section>
<section class="block"><div class="wrap">
  <h2>{t["contact"]}</h2>
  <p>{t["contact_p"]} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>'''

def chef(lang):
    t = L[lang]
    feats = "".join(f'<li class="feat">{icon(i)}<div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in t["feats"])
    shots = "".join(f'<figure class="shot"><div class="ph" role="img" aria-label="{t["shot_ph"]}"><span>{t["shot_ph"]}</span></div><figcaption>{n}</figcaption></figure>' for n in t["shots"])
    cta = f'<a class="btn" href="{STORE}">{t["play"]}</a>' if STORE else f'<span class="btn off" aria-disabled="true">{t["soon"]}</span>'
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
  <div class="shots">{shots}</div>
</div></section>
<section class="block alt"><div class="wrap two">
  <div><h2>{t["priv_h"]}</h2><p>{t["priv_p"]}</p><p><a href="../privacy/">{t["priv_link"]}</a></p></div>
  <div class="watch" aria-hidden="true">{icon("lock")}</div>
</div></section>'''

def policy(lang):
    t = L[lang]; out = [f'<section class="block policy"><div class="wrap"><h1>{t["pol_h"]}</h1><p class="lead">{t["pol_sub"]}</p>']
    for h, p, items in t["pol"]:
        if h: out.append(f"<h2>{h}</h2>")
        if p: out.append(f'<p>{p.format(mail=f"<a href=\"mailto:{EMAIL}\">{EMAIL}</a>")}</p>')
        if items: out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
    out.append("</div></section>")
    return "\n".join(out)

def notfound(lang):
    t = L[lang]
    return f'<section class="hero"><div class="wrap"><h1>{t["nf_title"]}</h1><p class="lead">{t["nf_p"]}</p><p><a class="btn" href="{BASE}{t["prefix"]}">{t["nf_back"]}</a></p></div></section>'

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

if __name__ == "__main__":
    for d in ("chefLab", "privacy", "en"): shutil.rmtree(d, ignore_errors=True)
    urls = []
    for lang in ("pt", "en"):
        t = L[lang]; pre = t["prefix"]
        write(f"{pre}index.html", page(lang, "", t["home_title"], home(lang), "home"))
        write(f"{pre}chefLab/index.html", page(lang, "chefLab", t["chef_title"], chef(lang), "chef", desc=t["chef_lead"]))
        write(f"{pre}privacy/index.html", page(lang, "privacy", t["pol_title"], policy(lang), "priv"))
        urls += [BASE + pre, BASE + pre + "chefLab/", BASE + pre + "privacy/"]
    write("404.html", page("pt", "", "404 · Daily Solutions", notfound("pt"), "").replace('href="favicon.svg"', 'href="' + BASE + 'favicon.svg"').replace('href="styles.css"', 'href="' + BASE + 'styles.css"'))
    write("favicon.svg", FAVICON)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    print("gerado:", len(urls), "páginas")
