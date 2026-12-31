#!/usr/bin/env python3
"""build-langs.py — собирает pt/ en/ es/ de/ из index.html. Запуск: python3 tools/build-langs.py
Тексты интерфейса берутся из LOCALES в index.html, описания для поиска и превью — из META ниже."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = json.loads(r"""{
 "pt": {
  "desc": "Apoios às pequenas empresas, secretário de IA, projetos da ilha. Saúde do cérebro, longevidade saudável, interface cérebro-computador não invasiva. Madeira.",
  "locale": "pt_PT",
  "image": "https://i.seedwave.pt/og-card-pt.jpg?v=2",
  "ld": {
   "@context": "https://schema.org",
   "@type": "ProfilePage",
   "url": "https://i.seedwave.pt/pt/",
   "inLanguage": "pt-PT",
   "description": "Apoios às pequenas empresas, secretário de IA, projetos da ilha. Saúde do cérebro, longevidade saudável, interface cérebro-computador não invasiva. Madeira.",
   "mainEntity": {
    "@type": "Person",
    "@id": "https://seedwave.pt/#igor",
    "name": "Igor Kartuzov",
    "alternateName": "Игорь Картузов",
    "url": "https://i.seedwave.pt/",
    "image": "https://i.seedwave.pt/photo.jpg",
    "email": "mailto:avatar@seedwave.pt",
    "knowsAbout": [
     "saúde do cérebro",
     "longevidade saudável",
     "interface cérebro-computador não invasiva",
     "neurotecnologia",
     "inteligência artificial",
     "apoios às pequenas empresas na Madeira"
    ],
    "sameAs": [
     "https://www.linkedin.com/in/igor-kartuzov/"
    ],
    "worksFor": {
     "@type": "Organization",
     "@id": "https://seedwave.pt/#organization",
     "name": "SeedWave",
     "url": "https://seedwave.pt/"
    },
    "subjectOf": {
     "@type": "WebPage",
     "url": "https://seedwave.pt/futuro/"
    }
   }
  },
  "aria": [
   "Idioma",
   "Mudar tema",
   "Escolha do idioma"
  ]
 },
 "en": {
  "desc": "Grants for small business, an AI secretary, island projects. Brain health, healthy longevity, non-invasive brain-computer interface. Madeira.",
  "locale": "en_GB",
  "image": "https://i.seedwave.pt/og-card-en.jpg?v=1",
  "ld": {
   "@context": "https://schema.org",
   "@type": "ProfilePage",
   "url": "https://i.seedwave.pt/en/",
   "inLanguage": "en",
   "description": "Grants for small business, an AI secretary, island projects. Brain health, healthy longevity, non-invasive brain-computer interface. Madeira.",
   "mainEntity": {
    "@type": "Person",
    "@id": "https://seedwave.pt/#igor",
    "name": "Igor Kartuzov",
    "alternateName": "Игорь Картузов",
    "url": "https://i.seedwave.pt/",
    "image": "https://i.seedwave.pt/photo.jpg",
    "email": "mailto:avatar@seedwave.pt",
    "knowsAbout": [
     "brain health",
     "healthy longevity",
     "non-invasive brain-computer interface",
     "neurotechnology",
     "artificial intelligence",
     "grants for small business in Madeira"
    ],
    "sameAs": [
     "https://www.linkedin.com/in/igor-kartuzov/"
    ],
    "worksFor": {
     "@type": "Organization",
     "@id": "https://seedwave.pt/#organization",
     "name": "SeedWave",
     "url": "https://seedwave.pt/"
    },
    "subjectOf": {
     "@type": "WebPage",
     "url": "https://seedwave.pt/futuro/en/"
    }
   }
  },
  "aria": [
   "Language",
   "Switch theme",
   "Choose language"
  ]
 },
 "es": {
  "desc": "Ayudas a pequeñas empresas, secretario de IA, proyectos de la isla. Salud cerebral, longevidad saludable, interfaz cerebro-computadora no invasiva. Madeira.",
  "locale": "es_ES",
  "image": "https://i.seedwave.pt/og-card-es.jpg?v=1",
  "ld": {
   "@context": "https://schema.org",
   "@type": "ProfilePage",
   "url": "https://i.seedwave.pt/es/",
   "inLanguage": "es",
   "description": "Ayudas a pequeñas empresas, secretario de IA, proyectos de la isla. Salud cerebral, longevidad saludable, interfaz cerebro-computadora no invasiva. Madeira.",
   "mainEntity": {
    "@type": "Person",
    "@id": "https://seedwave.pt/#igor",
    "name": "Igor Kartuzov",
    "alternateName": "Игорь Картузов",
    "url": "https://i.seedwave.pt/",
    "image": "https://i.seedwave.pt/photo.jpg",
    "email": "mailto:avatar@seedwave.pt",
    "knowsAbout": [
     "salud cerebral",
     "longevidad saludable",
     "interfaz cerebro-computadora no invasiva",
     "neurotecnología",
     "inteligencia artificial",
     "ayudas para pequeñas empresas en Madeira"
    ],
    "sameAs": [
     "https://www.linkedin.com/in/igor-kartuzov/"
    ],
    "worksFor": {
     "@type": "Organization",
     "@id": "https://seedwave.pt/#organization",
     "name": "SeedWave",
     "url": "https://seedwave.pt/"
    },
    "subjectOf": {
     "@type": "WebPage",
     "url": "https://seedwave.pt/futuro/es/"
    }
   }
  },
  "aria": [
   "Idioma",
   "Cambiar tema",
   "Elegir idioma"
  ]
 },
 "de": {
  "desc": "Förderung für kleine Unternehmen, KI-Sekretär, Projekte der Insel. Gehirngesundheit, gesunde Langlebigkeit, nicht-invasive Gehirn-Computer-Schnittstelle. Madeira.",
  "locale": "de_DE",
  "image": "https://i.seedwave.pt/og-card-de.jpg?v=1",
  "ld": {
   "@context": "https://schema.org",
   "@type": "ProfilePage",
   "url": "https://i.seedwave.pt/de/",
   "inLanguage": "de",
   "description": "Förderung für kleine Unternehmen, KI-Sekretär, Projekte der Insel. Gehirngesundheit, gesunde Langlebigkeit, nicht-invasive Gehirn-Computer-Schnittstelle. Madeira.",
   "mainEntity": {
    "@type": "Person",
    "@id": "https://seedwave.pt/#igor",
    "name": "Igor Kartuzov",
    "alternateName": "Игорь Картузов",
    "url": "https://i.seedwave.pt/",
    "image": "https://i.seedwave.pt/photo.jpg",
    "email": "mailto:avatar@seedwave.pt",
    "knowsAbout": [
     "Gehirngesundheit",
     "gesunde Langlebigkeit",
     "nicht-invasive Gehirn-Computer-Schnittstelle",
     "Neurotechnologie",
     "künstliche Intelligenz",
     "Förderung für kleine Unternehmen auf Madeira"
    ],
    "sameAs": [
     "https://www.linkedin.com/in/igor-kartuzov/"
    ],
    "worksFor": {
     "@type": "Organization",
     "@id": "https://seedwave.pt/#organization",
     "name": "SeedWave",
     "url": "https://seedwave.pt/"
    },
    "subjectOf": {
     "@type": "WebPage",
     "url": "https://seedwave.pt/futuro/de/"
    }
   }
  },
  "aria": [
   "Sprache",
   "Design wechseln",
   "Sprache wählen"
  ]
 }
}""")

def sub(pat, rep, s, n=1):
    s, k = re.subn(pat, rep, s, flags=re.S)
    assert k == n, f"{pat}: найдено {k}, ждали {n}"
    return s

def locale(src, l):
    block = re.search(r"\n  %s:\{(.*?)\}(?:,|\n)" % l, src, re.S)[1]
    return dict(re.findall(r'(\w+):"((?:[^"\\\\]|\\\\.)*)"', block))

def build(src, l, m):
    d, url, s = locale(src, l), f"https://i.seedwave.pt/{l}/", src
    esc = lambda t: html.escape(t, quote=True)
    s = sub(r'<html lang="ru">', lambda _: f'<html lang="{l}">', s)
    s = sub(r'(<meta name="description" content=")[^"]*', lambda x: x[1] + esc(m["desc"]), s)
    s = sub(r'(<meta property="og:description" content=")[^"]*', lambda x: x[1] + esc(m["desc"]), s)
    s = sub(r'(<meta property="og:title" content=")[^"]*', lambda x: x[1] + "Igor Kartuzov · SeedWave.pt", s)
    s = sub(r'<meta property="og:url" content="[^"]*">', lambda _: f'<meta property="og:url" content="{url}">\n<meta property="og:locale" content="{m["locale"]}">', s)
    s = sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*', lambda x: x[1] + m["image"], s, 2)
    s = sub(r'<link rel="canonical" href="[^"]*">', lambda _: f'<link rel="canonical" href="{url}">', s)
    s = sub(r'<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">' + json.dumps(m["ld"], ensure_ascii=False) + f'</script>\n<script>window.PAGE_LANG="{l}"</script>', s)
    def text(x):
        return x[1] + esc(d[x[2]]) + "<"          # нет ключа — сборка падает, а не молчит
    s = re.sub(r'(<[^>]*data-i18n="(\w+)"[^>]*>)[^<]*<', text, s)
    s = s.replace("https://seedwave.pt/avatar/pt/?room=", f"https://seedwave.pt/avatar/{l}/?room=")
    s = sub(r'(data-futuro href=")[^"]*', lambda x: x[1] + "https://seedwave.pt/futuro/" + ("" if l == "pt" else l + "/") + "?utm_source=card", s)
    s = sub(r'(data-cerebro href=")[^"]*', lambda x: x[1] + "https://seedwave.pt/cerebro/" + ("" if l == "pt" else l + "/") + "?utm_source=card", s)
    a = m["aria"]
    for old, new in (("Язык", a[0]), ("Сменить тему", a[1]), ("Выбор языка", a[2])):
        s = sub(f'aria-label="{old}"', lambda _: f'aria-label="{new}"', s)
    s = sub(r'(id="langBtn"[^>]*>)RU<', lambda x: x[1] + l.upper() + "<", s)
    return s

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8", newline="") as f:
        src = f.read()
    for l, m in META.items():
        with open(os.path.join(ROOT, l, "index.html"), "w", encoding="utf-8", newline="") as f:
            f.write(build(src, l, m))
        print(l, "собрана")
