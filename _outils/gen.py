#!/usr/bin/env python3
"""Génère le site statique SVS dans le dossier passé en argument."""
import os, sys, html

OUT = sys.argv[1]
CDN = "https://cdn.soloist.ai/1295e659-0a60-41f0-b3bf-bfbbee9780d5/"
BOOK = "https://member-app.deciplus.pro/salle-svs"

# Images : clé -> (fichier local attendu, URL de secours Solo)
IMAGES = {
    "hero": "14b56269-fe19-45dd-a6c1-ee5596b4833d",
    "bouger": "90d43b09-8ffa-4dee-a216-2db1c87f0906",
    "depasser": "c159d4fb-6a26-43db-9eff-213fcb9aa931",
    "accompagne": "14b56269-fe19-45dd-a6c1-ee5596b4833d",
    "pourquoi": "18a8b3fb-5681-4701-9d0c-505afc5bf90f",
    "comptoir": "fad57a7b-497f-4005-b186-c1f18a8d6b83",
    "boris": "07559dfe-3089-43f8-ae06-82574f429f54",
    "lea": "73212ac4-dda7-4ca4-8649-f78fcb7ac5cb",
    "benjamin": "8c426a7f-3e90-4ebb-9c9b-2407acdbb36d",
    "pauline": "22a4562f-b878-4472-a5c0-29e15a1d7674",
    "marion": "ca9d1a75-661a-44a5-9538-c1dfdba42e93",
    "stella": "fc7b200d-e37f-438e-9c0e-c2fed0ee997d",
    "stephanie": "b4338ead-aae3-4716-b4d9-954ea5184db3",
    "tour": "464d350e-d843-4a5e-9b09-9b437ddb9f9a",
    "hyrox": "fe6a3ecf-ab2b-486b-b770-06f748ec545a",
    "musculation": "16f5045a-2f06-4dcb-a2fa-3fa81955ebc9",
    "musculation-svs": "a978d71e-3df3-4784-91b8-322c9a8b9824",
    "cardio": "d6cae1e1-af47-4831-af98-13ad2c91ab59",
    "gainage": "f0f1562b-68de-4c87-af4f-402ea9c9eb72",
    "dos": "90d43b09-8ffa-4dee-a216-2db1c87f0906",
    "yoga": "e55695af-9f6f-4b4c-90df-c8f21c63eba2",
    "pilates": "24076f0d-085a-4d71-8a30-cc990ca15153",
    "reformer": "817bfa68-5ec7-47a0-a3d0-cf6dd3cc6722",
    "boxfit": "984376c9-8372-428f-8429-a7fd09ede174",
    "studio-wellness": "f9685ca8-6bad-4511-a9f1-fdc900b42a92",
    "studio-coaching": "36d303c1-11f2-4dd0-8108-e3c14a086dc0",
}
UNSPLASH = {
    "sc-yoga": "https://images.unsplash.com/photo-1579454563399-9da67b065830?w=900&q=75&auto=format&fit=crop",
    "sc-run": "https://images.unsplash.com/photo-1659614404055-670edff49a1b?w=900&q=75&auto=format&fit=crop",
    "sc-pilates": "https://images.unsplash.com/photo-1717839339049-2aba90aaabc1?w=900&q=75&auto=format&fit=crop",
}


def img(key, big=False):
    """Image locale si présente dans images/, sinon l'URL d'origine."""
    for ext in ("webp", "jpg", "jpeg", "png"):
        if os.path.exists(os.path.join(OUT, "images", f"{key}.{ext}")):
            return f"images/{key}.{ext}"
    if key in UNSPLASH:
        return UNSPLASH[key]
    return f"{CDN}{IMAGES[key]}_{'2048x2048' if big else '1040x1040'}.webp"


e = html.escape
NAV = [("nos-activites.html", "Nos activités"), ("les-studios.html", "Les studios"),
       ("social-club.html", "Social Club"), ("reserver.html", "Réserver")]


JSONLD = """<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":["SportsActivityLocation","HealthClub"],"name":"Studio de coaching SVS","url":"https://svs-studio.fr/","telephone":"+33783966649","email":"sallesvs@yahoo.com","image":"https://svs-studio.fr/images/hero.webp","description":"Salle de sport et coaching sportif au Cannet-des-Maures : Hyrox, musculation, Boxfit, Pilates, Reformer, yoga, sport santé.","address":{"@type":"PostalAddress","streetAddress":"83 impasse du Vallon des Fourches","postalCode":"83340","addressLocality":"Le Cannet-des-Maures","addressCountry":"FR"},"sameAs":["https://member-app.deciplus.pro/salle-svs"]},
{"@type":["SportsActivityLocation","HealthClub"],"name":"SVS Studio Wellness","url":"https://svs-studio.fr/les-studios.html","telephone":"+33783966649","description":"Studio Pilates, Reformer, yoga et atelier du dos au Cannet-des-Maures.","address":{"@type":"PostalAddress","streetAddress":"Les Terrasses de la Gare","postalCode":"83340","addressLocality":"Le Cannet-des-Maures","addressCountry":"FR"}}
]}
</script>"""


def page(fname, title, desc, body):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{e(t)}</a>' for h, t in NAV)
    doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img('hero', True) if img('hero').startswith('http') else 'https://svs-studio.fr/' + img('hero')}">
<link rel="canonical" href="https://svs-studio.fr/{'' if fname == 'index.html' else fname}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bai+Jamjuree:wght@400;500;600;700&family=Nunito+Sans:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{JSONLD if fname == 'index.html' else ''}
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="index.html" aria-label="SVS, accueil">SVS</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Menu">
      <span></span><span></span><span></span>
    </button>
    <nav id="nav" class="nav">{nav}
      <a class="btn btn-small" href="{BOOK}" target="_blank" rel="noopener">Séance découverte</a>
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="logo" href="index.html">SVS</a>
      <p>Coaching sportif, Hyrox, Pilates &amp; Reformer au Cannet-des-Maures.</p>
    </div>
    <div>
      <h4>Studio Wellness</h4>
      <p>Les Terrasses de la Gare<br>83340 Le Cannet-des-Maures</p>
    </div>
    <div>
      <h4>Studio Coaching</h4>
      <p>83 impasse du Vallon des Fourches<br>83340 Le Cannet-des-Maures</p>
    </div>
    <div>
      <h4>Contact</h4>
      <p><a href="tel:+33783966649">07 83 96 66 49</a><br><a href="mailto:sallesvs@yahoo.com">sallesvs@yahoo.com</a></p>
    </div>
    <div>
      <h4>Plan du site</h4>
      <p><a href="index.html">Accueil</a><br>{'<br>'.join(f'<a href="{h}">{e(t)}</a>' for h, t in NAV)}</p>
    </div>
  </div>
  <div class="wrap footer-bottom">© 2026 SVS · <a href="mentions-legales.html">Mentions légales</a></div>
</footer>
<script>
  const b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
  b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);}});
  const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target);}}}}),{{threshold:.12}});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
</script>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def cta(title, text, label):
    return f"""<section class="cta" style="--bg:url('{img('tour', True)}')">
  <div class="wrap narrow reveal">
    <h2>{title}</h2>
    <p>{text}</p>
    <a class="btn" href="{BOOK}" target="_blank" rel="noopener">{label}</a>
  </div>
</section>"""


def card(key, title, text, meta="", alt=None):
    return f"""<article class="card reveal">
  <div class="card-img"><img src="{img(key)}" alt="{e(alt or title)}" loading="lazy"></div>
  <div class="card-body">
    <h3>{title}</h3>
    {f'<p class="meta">{meta}</p>' if meta else ''}
    <p>{text}</p>
  </div>
</article>"""


def split(key, inner, reverse=False, alt=""):
    return f"""<section class="section">
  <div class="wrap split{' reverse' if reverse else ''}">
    <div class="split-img reveal"><img src="{img(key, True)}" alt="{e(alt)}" loading="lazy"></div>
    <div class="split-text reveal">{inner}</div>
  </div>
</section>"""


# ---------------- Accueil ----------------
TEAM = [
    ("boris", "Boris", "Fondateur • Enseignant APA • Coach Hyrox Performance • Instructeur Pilates",
     "À l’origine de SVS, Boris défend une vision simple : rendre le sport accessible à tous et permettre à chacun de progresser grâce à un accompagnement adapté. De la reprise d’activité à la performance, il place la qualité du mouvement et du coaching au centre de sa pratique."),
    ("lea", "Léa", "Co-gérante • Community manager • Administratif",
     "Léa participe au quotidien à faire vivre SVS et à créer une expérience fluide et accueillante pour chacun. Organisation, communication et vie du studio : elle œuvre en coulisses comme sur le terrain pour faire grandir l’univers SVS."),
    ("benjamin", "Benjamin", "Coach fonctionnel • BPJEPS • Level 1 HYROX • StrongFirst",
     "Benjamin accompagne chacun dans le développement de sa force, de sa condition physique et de ses performances. Bienveillant et attentif, il sait adapter l’intensité pour permettre à chacun de progresser à son niveau."),
    ("pauline", "Pauline", "Professeure de yoga",
     "Pauline vous accompagne à travers une pratique du yoga mêlant mouvement, respiration et mobilité. Une approche qui permet aussi bien de ralentir et relâcher les tensions que de développer une pratique plus dynamique."),
    ("marion", "Marion", "Kinésithérapeute • Instructrice Pilates",
     "Marion apporte son expertise du corps et du mouvement aux séances de Pilates. Son approche précise et attentive permet de travailler mobilité, contrôle et renforcement dans le respect des capacités de chacun."),
    ("stella", "Stella", "Coach sportive • CQP • Coach Pilates & Pilates Reformer",
     "Stella accompagne les pratiquants en Pilates et Reformer avec une approche dynamique et progressive. Elle veille à la qualité des mouvements tout en adaptant les exercices au niveau et aux objectifs de chacun."),
    ("stephanie", "Stéphanie", "Accueil et Comptoir",
     "Stéphanie vous accueille au studio et fait vivre le Comptoir au quotidien. Présente pour vous renseigner, vous orienter ou simplement partager un moment convivial, elle contribue pleinement à l’esprit chaleureux de SVS."),
]
REVIEWS = [
    ("SVS a complètement transformé ma routine de bien-être. Le coaching personnalisé est exceptionnel, et l'ambiance du lieu est à la fois apaisante et motivante. Je recommande vivement !", "Laetitia"),
    ("Un espace unique où le sport, la santé et la communauté se rencontrent. Les cours de Pilates et Yoga sont de très haute qualité, et le coffee shop healthy est un vrai plus. Un endroit inspirant et chaleureux.", "Isabelle"),
    ("Je détestais le sport avant de découvrir SVS. Ici, je me suis sentie accompagnée dès le premier jour.", "Sylvie"),
    ("J’ai préparé mon premier Hyrox ici, pendant que ma femme suivait les cours de Pilates. Le même abonnement nous permet de profiter des deux univers.", "Stéphane"),
]

home = f"""<section class="hero" style="--bg:url('{img('hero', True)}')">
  <div class="wrap hero-inner">
    <p class="eyebrow">Le Cannet-des-Maures</p>
    <h1>Deux studios,<br><span>un seul abonnement</span></h1>
    <p class="lead">Un accompagnement pensé pour vous.</p>
    <div class="hero-actions">
      <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Réserver une séance découverte</a>
      <a class="btn btn-ghost" href="nos-activites.html">Nos activités</a>
    </div>
  </div>
</section>

<section class="section intro">
  <div class="wrap narrow center reveal">
    <p class="eyebrow">Bougez mieux, vivez mieux !</p>
    <h2>Chaque personne mérite un accompagnement qui lui ressemble.</h2>
    <p>Parce que chaque parcours est unique, nous avons imaginé deux lieux, plusieurs expertises et un accompagnement personnalisé pour permettre à chacun de trouver sa façon de bouger.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <h2 class="section-title reveal">Découvrez l’univers SVS</h2>
    <div class="grid grid-3">
      {card('bouger', 'Mieux bouger', 'Retrouver de la mobilité, prévenir les douleurs et prendre soin de son corps. Et des séances « sport santé » encadrées par un coach médico-social.', 'Sport santé • Yoga • Pilates • Reformer • Atelier du dos')}
      {card('depasser', 'Se dépasser', 'Progresser à son rythme, du premier entraînement jusqu’à la préparation d’un objectif.', 'Hyrox • Boxfit • Gainage • Musculation')}
      {card('accompagne', 'Être accompagné', 'Un accompagnement individuel conçu autour de vos objectifs et de votre mode de vie.', 'Coaching privé • Bilans • Programmes personnalisés')}
    </div>
  </div>
</section>

{split('pourquoi', '''<p class="eyebrow">Pourquoi choisir SVS ?</p>
<h2>Un accompagnement pensé pour chacun</h2>
<p>Chez SVS, nous ne proposons pas simplement des cours. Nous avons imaginé un lieu où chacun peut trouver sa façon de bouger, quels que soient son âge, son niveau ou son objectif.</p>
<ul class="checks">
  <li>Deux studios, un seul abonnement</li>
  <li>Des séances limitées à 6 ou 12 personnes</li>
  <li>Fondé par un enseignant en Activité Physique Adaptée</li>
  <li>Une équipe aux expertises complémentaires, de la reprise d’activité à la performance</li>
</ul>
<p class="quote">Parce qu’au fond, ce n’est pas votre niveau qui compte. C’est la qualité de l’accompagnement que vous recevez.</p>''', alt='Séance au studio SVS')}

{split('comptoir', '''<p class="eyebrow">Le Comptoir &amp; le Social Club</p>
<h2>Le mouvement crée des rencontres</h2>
<p>Chez SVS, une séance ne s’arrête pas au dernier exercice. Le Comptoir et le Social Club prolongent l’expérience dans un lieu chaleureux où l’on prend le temps d’échanger, travailler ou simplement partager un café.</p>
<a class="btn btn-ghost" href="social-club.html">Découvrir le Social Club</a>''', reverse=True, alt='Le Comptoir SVS')}

<section class="section alt">
  <div class="wrap">
    <h2 class="section-title reveal">Ils nous font confiance</h2>
    <div class="grid grid-4">
      {''.join(f'<figure class="review reveal"><blockquote>« {e(t)} »</blockquote><figcaption>{n}</figcaption></figure>' for t, n in REVIEWS)}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2 class="section-title reveal">L’équipe SVS</h2>
    <div class="grid grid-team">
      {''.join(f'<article class="member reveal"><img src="{img(k)}" alt="{n}, {e(r)}" loading="lazy"><h3>{n}</h3><p class="meta">{e(r)}</p><p>{e(t)}</p></article>' for k, n, r, t in TEAM)}
    </div>
  </div>
</section>

{cta('Et si c’était votre tour ?', 'Que vous souhaitiez retrouver le plaisir de bouger, reprendre confiance ou préparer un objectif, notre équipe vous accompagne.', 'Réserver ma séance découverte')}
"""
page("index.html", "SVS | Salle de sport & coaching au Cannet-des-Maures : Hyrox, Pilates, Reformer",
     "SVS, salle de sport au Cannet-des-Maures : deux studios, un seul abonnement. Coaching sportif, Hyrox, Pilates, Reformer, yoga et sport santé. Première séance offerte.", home)

# ---------------- Activités ----------------
ACT = [
    ("hyrox", "Hyrox", "Courir, pousser, tirer, porter : un entraînement complet qui associe endurance et force. Pour se dépasser, progresser et, pour ceux qui le souhaitent, se préparer à la compétition."),
    ("musculation", "Musculation", "Développer sa force, sa masse musculaire et ses capacités physiques grâce à un entraînement structuré et progressif, accompagné par nos coachs. Que ce soit pour préparer une compétition ou sculpter son corps."),
    ("musculation-svs", "Musculation SVS", "Une séance pensée pour la remise en forme. Développer sa force, retrouver confiance dans ses capacités et apprendre à soulever et porter en toute sécurité."),
    ("cardio", "Circuit cardio SVS", "Une séance pensée pour la remise en forme. Améliorer son endurance et ses capacités cardio-respiratoires grâce à un travail progressif, accessible et sans impact."),
    ("gainage", "Gainage SVS", "Une séance pensée pour la remise en forme, adaptable jusqu’à un travail très exigeant. Renforcer profondément le corps, gagner en stabilité et construire un tronc solide et fonctionnel."),
    ("dos", "Atelier du dos", "Retrouver de la mobilité et de la confiance dans ses mouvements. Un travail progressif de mobilité, coordination, équilibre et renforcement pour prendre soin de son dos au quotidien."),
    ("yoga", "Yoga", "Bouger, respirer et se recentrer. Une pratique qui développe mobilité, souplesse et conscience du corps, du yoga doux au Vinyasa plus dynamique."),
    ("pilates", "Pilates", "Renforcer le corps en profondeur grâce à un travail précis de respiration, posture et contrôle. Une pratique complète pour gagner en stabilité, mobilité et maîtrise du mouvement."),
    ("reformer", "Pilates Reformer", "Le Pilates assisté par machine pour travailler avec précision, fluidité et résistance. Une pratique complète qui permet aussi bien d’accompagner que de challenger le mouvement."),
    ("boxfit", "Boxfit", "L’énergie de la boxe sans combat. Enchaînements, cardio et renforcement pour se défouler, développer sa condition physique et repousser ses limites."),
]
act = f"""<section class="page-hero">
  <div class="wrap narrow center">
    <p class="eyebrow">Nos activités</p>
    <h1>À chacun sa façon de bouger</h1>
    <p class="lead">Chez SVS, certaines séances sont pensées dès le départ pour la reprise d’activité, les débutants ou ceux qui souhaitent retrouver confiance dans le mouvement. D’autres sont conçues pour aller plus loin et se dépasser.</p>
    <p>Dans les deux cas, nos coachs adaptent les exercices pour que chacun puisse évoluer à son niveau. Des profils différents peuvent ainsi s’entraîner ensemble, sans que personne ne soit laissé de côté.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2 class="section-title reveal">Les disciplines</h2>
    <div class="grid grid-3">{''.join(card(k, t, d) for k, t, d in ACT)}</div>
  </div>
</section>
{cta('Envie d’essayer SVS ?', 'Créez votre espace SVS, choisissez l’activité et le créneau qui vous correspondent, puis laissez-vous guider pour réserver votre première séance.', 'Réserver ma séance d’essai')}
"""
page("nos-activites.html", "Nos activités | SVS Le Cannet-des-Maures",
     "Hyrox, musculation, circuit cardio, gainage, atelier du dos, yoga, Pilates, Pilates Reformer et Boxfit chez SVS au Cannet-des-Maures.", act)

# ---------------- Studios ----------------
MAP = "https://www.google.com/maps/search/?api=1&query="
studios = f"""<section class="page-hero">
  <div class="wrap narrow center">
    <p class="eyebrow">Les studios</p>
    <h1>Deux studios, une seule expérience</h1>
    <p class="lead">Deux espaces complémentaires, pensés pour vous permettre de bouger selon vos envies, vos besoins et vos objectifs.</p>
    <p>Du Sport Santé à la performance, du Reformer à HYROX, votre abonnement vous donne accès aux deux studios et à tout l’univers SVS.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap grid grid-2">
    {card('studio-wellness', 'Studio Wellness', 'Un espace lumineux dédié au mouvement, au bien-être et au Sport Santé. Bouger avec précision, retrouver de la mobilité, renforcer son corps et prendre soin de soi, quel que soit son niveau.<br><a class="addr" href="' + MAP + 'Les+Terrasses+de+la+Gare+83340+Le+Cannet-des-Maures" target="_blank" rel="noopener">📍 Les Terrasses de la Gare, 83340 Le Cannet-des-Maures</a>', 'Yoga • Pilates • Reformer • Atelier du dos')}
    {card('studio-coaching', 'Studio Coaching', 'Un espace conçu pour développer ses capacités physiques, progresser et se dépasser. De la remise en forme à la préparation d’un objectif, chacun évolue à son rythme avec l’accompagnement des coachs.<br><a class="addr" href="' + MAP + '83+impasse+du+Vallon+des+Fourches+83340+Le+Cannet-des-Maures" target="_blank" rel="noopener">📍 83 impasse du Vallon des Fourches, 83340 Le Cannet-des-Maures</a>', 'HYROX • Boxfit • Musculation • Séances SVS')}
  </div>
</section>
{split('comptoir', '''<p class="eyebrow">Le Comptoir SVS</p>
<h2>Bouger. Se retrouver. Prendre le temps.</h2>
<p>Le Comptoir est le point de rencontre de SVS. Avant ou après une séance, on s’y retrouve pour boire un café, échanger ou simplement profiter d’un moment ensemble.</p>
<p class="meta">Café • Matcha • Smoothies • Protéines • Collations</p>
<p>📍 Les Terrasses de la Gare, 83340 Le Cannet-des-Maures</p>
<p class="quote">Parce que chez SVS, prendre soin de soi ne s’arrête pas à la fin de la séance.</p>''', alt='Le Comptoir SVS')}
{cta('Deux studios, une seule façon de commencer', 'Que vous souhaitiez reprendre une activité, prendre soin de votre corps ou vous dépasser, commencez par découvrir SVS.', 'Créer mon espace SVS')}
"""
page("les-studios.html", "Les studios | SVS Le Cannet-des-Maures",
     "Le Studio Wellness et le Studio Coaching SVS au Cannet-des-Maures, et le Comptoir SVS : café, matcha, smoothies.", studios)

# ---------------- Social Club ----------------
EVENTS = [
    ("sc-yoga", "27 septembre", "Yoga &amp; Brunch", "Une séance de yoga (1h30) pour bouger, respirer et se recentrer, suivie d’un brunch à partager ensemble.", "Yoga 1h30 • Brunch • 14 places • 55 €"),
    ("sc-run", "18 octobre", "Run / Walk &amp; Brunch", "Une sortie accessible en course ou en marche (1h30), suivie d’un brunch pour se retrouver et partager un moment convivial.", "Run / Walk 1h30 • Brunch • 30 places • 39 €"),
    ("sc-pilates", "22 novembre", "Pilates &amp; Brunch", "Une séance de Pilates (1h30) pour renforcer, mobiliser et prendre soin de son corps, suivie d’un brunch à partager.", "Pilates 1h30 • Brunch • 14 places • 55 €"),
]
social = f"""<section class="hero hero-short" style="--bg:url('{img('comptoir', True)}')">
  <div class="wrap hero-inner">
    <p class="eyebrow">SVS Social Club</p>
    <h1>Un dimanche par mois,<br><span>une expérience à partager</span></h1>
  </div>
</section>
<section class="section">
  <div class="wrap narrow center reveal">
    <p class="lead">Le Social Club, c’est le rendez-vous mensuel de SVS. Un dimanche par mois, on se retrouve pour bouger autrement, partager une expérience et prendre le temps de se retrouver.</p>
    <p>Pilates &amp; Brunch, Yoga &amp; Brunch, Run &amp; Brunch… chaque mois, un nouveau rendez-vous.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2 class="section-title reveal">Les rendez-vous du Social Club</h2>
    <div class="grid grid-3">{''.join(card(k, f'<span class="date">{d}</span>{t}', txt, m, alt=t.replace('&amp;', '&')) for k, d, t, txt, m in EVENTS)}</div>
  </div>
</section>
<section class="section">
  <div class="wrap narrow center reveal">
    <h2>Envie de participer ?</h2>
    <p>Retrouvez les rendez-vous du Social Club directement depuis votre espace SVS.</p>
    <p><strong>Première connexion ?</strong> Créez votre compte, puis rendez-vous dans le planning à la date de l’événement. Vous pourrez acheter votre place depuis la Boutique et finaliser votre réservation.</p>
    <a class="btn" href="{BOOK}" target="_blank" rel="noopener">Voir les événements &amp; réserver</a>
  </div>
</section>
"""
page("social-club.html", "Social Club | SVS Le Cannet-des-Maures",
     "Le SVS Social Club : un dimanche par mois, Yoga, Pilates ou Run & Brunch au Cannet-des-Maures.", social)

# ---------------- Réserver ----------------
resa = f"""<section class="page-hero">
  <div class="wrap narrow center">
    <p class="eyebrow">Réserver</p>
    <h1>Trouvez votre façon de vivre SVS</h1>
    <p class="lead">Que vous souhaitiez pratiquer régulièrement ou garder plus de liberté, SVS vous propose plusieurs façons de nous rejoindre.</p>
    <p>Abonnement annuel, carnets ou séances à l’unité : choisissez la formule qui correspond à votre rythme et à vos envies.</p>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <h2 class="section-title reveal">Les formules SVS</h2>
    <div class="grid grid-3">
      {card('gainage', 'Abonnement SVS', 'Faites de SVS votre routine et choisissez le rythme qui vous correspond : 1, 2, 3, 4 ou 5 séances par semaine. Deux studios et plusieurs disciplines pour varier les pratiques tout au long de l’année.', 'Engagement 12 mois')}
      {card('reformer', 'Carnet 10 séances', 'La liberté de pratiquer selon vos disponibilités et vos envies. 10 séances à utiliser à votre rythme.', 'Sans engagement')}
      {card('depasser', 'Coaching privé', 'Un accompagnement individuel construit autour de vous, de votre niveau et de vos objectifs. Bilan, programmation et séances personnalisées.', '100 % personnalisé')}
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2 class="section-title reveal">Comment ça marche ?</h2>
    <ol class="steps">
      <li class="reveal"><span>1</span><h3>Venez vivre l’expérience SVS</h3><p>Votre première séance est offerte.</p></li>
      <li class="reveal"><span>2</span><h3>Faisons le point ensemble</h3><p>Après votre séance, nous échangeons sur vos envies, votre rythme et vos objectifs.</p></li>
      <li class="reveal"><span>3</span><h3>Choisissez votre rythme</h3><p>Abonnement ou carnet : choisissez ensuite librement la formule adaptée.</p></li>
    </ol>
  </div>
</section>
{cta('Prêt à découvrir SVS ?', 'Votre première séance est offerte. Venez découvrir nos studios, rencontrer l’équipe et vivre l’expérience SVS avant de choisir votre formule.', 'Réserver ma séance d’essai')}
"""
page("reserver.html", "Réserver | SVS Le Cannet-des-Maures",
     "Abonnement SVS, carnet 10 séances ou coaching privé. Première séance offerte au Cannet-des-Maures.", resa)

# ---------------- Mentions légales (à compléter) ----------------
legal = """<section class="page-hero"><div class="wrap narrow">
<h1>Mentions légales</h1>
<h3>Éditeur du site</h3>
<p>Boris Encinas, entrepreneur individuel (EI), nom commercial SVS<br>83 impasse du Vallon des Fourches, 83340 Le Cannet-des-Maures<br>SIRET : 821 263 548 00033<br>Directeur de la publication : Boris Encinas<br>Téléphone : <a href="tel:+33783966649">07 83 96 66 49</a><br>E-mail : <a href="mailto:sallesvs@yahoo.com">sallesvs@yahoo.com</a></p>
<h3>Hébergement</h3>
<p>GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h3>Données personnelles</h3>
<p>Ce site ne dépose pas de cookie et ne collecte aucune donnée personnelle. Les réservations sont gérées sur la plateforme Deciplus, soumise à sa propre politique de confidentialité.</p>
<h3>Crédits photos</h3>
<p>Photos SVS. Certaines illustrations du Social Club : Unsplash.</p>
</div></section>"""
page("mentions-legales.html", "Mentions légales | SVS", "Mentions légales du site SVS.", legal)

with open(os.path.join(OUT, "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#15141a"/><text x="32" y="41" font-family="Arial,sans-serif" font-weight="700" font-size="22" fill="#d3a259" text-anchor="middle">SVS</text></svg>')
with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("svs-studio.fr\n")
print("ok")
