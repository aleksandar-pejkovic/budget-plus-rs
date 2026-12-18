"""Generate the homepage body while preserving its product/organization metadata."""
import json
import re
from pathlib import Path
from site_layout import header, footer

ROOT = Path(__file__).resolve().parents[1]

MODULES = [
    ("knjizenje", "Knjiženje", "Izaberite SPIRI izvod ili e-fakture, odnosno učitajte ISKRA obračun. Budžet+ priprema knjiženje, a vi proveravate nalog.", [
        ("spiri-izvodi-skole", "SPIRI izvodi"), ("knjizenje-e-faktura-za-skole", "E-fakture"), ("iskra-obracuni-knjizenje", "ISKRA obračuni")]),
    ("spiri-placanja", "Plaćanje", "Pripremite jedan fajl za kumulativno plaćanje više e-faktura u SPIRI-ju ili koristite šablone za redovna plaćanja.", [
        ("spiri-kumulativno-placanje", "Kumulativno plaćanje"), ("rucni-unos-spiri-placanja", "Ručni unos i šabloni")]),
    ("izvestaji", "Izveštaji", "Iz postojećih knjiženja pripremite ORIS izvoz i obrasce za ISPFI: Obrazac IB (ranije Obrazac 5) i Obrazac BS za godišnji izveštaj.", [
        ("oris-izvoz-za-skole", "ORIS izvoz"), ("obrazac-5-ispfi", "Obrasci IB i BS za ISPFI")]),
]

OTHER_SOLUTIONS = [
    ("budzet", "izvrsenje-budzeta-skola", "Plan i izvršenje budžeta"),
    ("sredstva", "osnovna-sredstva-skola", "Osnovna sredstva"),
    ("ucenici", "uplate-ucenika", "Uplate učenika"),
    ("godina", "zatvaranje-poslovne-godine", "Zatvaranje poslovne godine"),
]

FAQ = [
    ("Kako izgleda kratak razgovor?", "Prolazimo kroz poslove koji su najvažniji vašoj školi i po potrebi pokazujemo kako se rade u programu."),
    ("Da li su podaci kod nas?", "Program radi lokalno na vašem računaru. Za povezivanje sa državnim sistemima i preuzimanje podataka iz njih potrebna je internet veza."),
    ("Da li program zamenjuje proveru računovođe?", "Ne. Računovođa proverava dokument, klasifikaciju i rezultat automatskog knjiženja."),
    ("Kako počinje korišćenje?", "Pozovite nas ili nam pišite da dogovorimo instalaciju i pripremu za početak rada."),
    ("Kakva podrška je dostupna?", "Podrška obuhvata instalaciju, podešavanje i korišćenje Budžet+ programa. Dostupna je radnim danima od 9 do 15 časova, telefonom, emailom, putem Viber-a ili WhatsApp-a. Rad na daljinu dogovaramo prema potrebi."),
]


def render_body():
    faq = "".join(f'<details class="faq-item"><summary>{q}<span aria-hidden="true">+</span></summary><p>{a}</p></details>' for q, a in FAQ)
    module_html = "".join(
        f'<article class="capability" id="{anchor}"><div class="capability-copy"><h3>{title}</h3><p>{description}</p></div><div class="capability-links">'
        + "".join(f'<a href="{slug}/">{label} <span aria-hidden="true">→</span></a>' for slug, label in links)
        + '</div></article>' for anchor, title, description, links in MODULES
    )
    other = "".join(f'<li id="{anchor}"><a href="{slug}/">{label} <span aria-hidden="true">→</span></a></li>' for anchor, slug, label in OTHER_SOLUTIONS)
    return f'''<body>
{header()}
<main id="main-content">
<section class="hero" id="pocetna"><div class="container hero-grid">
  <div class="hero-copy"><p class="eyebrow"><span class="status-dot"></span> Za računovođe u osnovnim i srednjim školama</p>
    <h1>Završite knjiženje<br><span>ranije.</span></h1>
    <div class="hero-intro"><p>Izaberite SPIRI izvod ili e-fakture koje želite da knjižite. Budžet+ priprema nalog. Učitajte ISKRA obračun i program ga proknjiži.</p></div>
    <div class="cta-group"><a class="btn primary" href="tel:+381659170989">Pozovite nas <span aria-hidden="true">→</span></a><a class="text-link" href="mailto:aleksandar.pejkovic@budzetplus.rs">Pošaljite email</a></div>
    <p class="hero-phone"><a href="#kontakt">Kontakt forma</a></p>
  </div>
  <div class="trust-strip"><p>Razvija ga <strong>školski računovođa</strong> u saradnji sa kolegama iz struke.</p><p>Koristi ga <strong>više od 50 škola.</strong></p><p>Lokalna instalacija. <strong>Podaci ostaju u ustanovi.</strong></p></div>
  <figure class="hero-product hero-journal" id="primer-knjizenja">
    <div class="product-label"><span>Primer knjiženja</span><span>Demonstracioni podaci</span></div>
    <div class="hero-demo-frame">
      <a class="zoom-image" href="assets/img/demo-spiri-izvod.png">
        <img src="assets/img/demo-spiri-izvod.png" alt="Otvorite ceo prikaz naloga iz SPIRI izvoda" width="4032" height="1296" fetchpriority="high">
        <span class="hero-zoom-text" aria-hidden="true">Uvećajte nalog <span>↗</span></span>
      </a>
      <div class="hero-demo-overlay" aria-hidden="true" hidden>
        <div class="hero-demo-scene" data-scene="izvod">
          <p>1. Izaberite izvod</p>
          <div class="hero-demo-crop"><img data-src="assets/img/spiri-izbor.png" alt="" width="1800" height="129"></div>
        </div>
        <div class="hero-demo-scene" data-scene="klik">
          <p>2. Kliknite na „Proknjiži“</p>
          <img data-src="assets/img/spiri-dugme.png" alt="" width="164" height="78">
        </div>
        <div class="hero-demo-scene" data-scene="nalog">
          <p>3. Otvorite nalog</p>
          <img data-src="assets/img/spiri-potvrda.png" alt="" width="768" height="258">
        </div>
      </div>
    </div>
    <figcaption><span>Izaberite izvod, kliknite na „Proknjiži“ i otvorite nalog.</span><button class="hero-demo-replay" type="button" hidden>Pogledajte ponovo</button></figcaption>
  </figure>
</div></section>

<section class="section capabilities-section" id="mogucnosti"><div class="container" id="resenja">
  <div class="section-heading"><h2>Od knjiženja do izveštaja</h2></div>
  <div class="capabilities">{module_html}</div>
  <h3 class="more-solutions-title">Još mogućnosti</h3>
  <ul class="more-solutions">{other}</ul>
</div></section>

<section class="section" id="podrska"><div class="container"><div class="section-heading">
  <div><p class="eyebrow">Podrška</p><h2>Od instalacije do svakodnevnog rada</h2></div>
  <p>Pomažemo oko instalacije, pripreme i prvih knjiženja. Za pitanja o radu u programu dostupni smo radnim danima od 9 do 15 časova.</p>
</div></div></section>

<section class="section faq-section" id="faq"><div class="container faq-grid"><div><p class="eyebrow">Pre nego što se upoznamo</p><h2>Odgovori na česta pitanja.</h2><p>Za sve ostalo, tu smo.</p><a class="text-link js-question" href="#kontakt">Postavite pitanje <span aria-hidden="true">→</span></a></div><div class="faq-list">{faq}</div></div></section>

<section class="section contact-section" id="kontakt"><div class="container contact-grid"><div class="contact-copy"><p class="eyebrow">Sledeći korak</p><h2>Razgovarajte sa autorom programa.</h2><p>Pozovite nas ili nam pišite. Ako vam više odgovara, pošaljite upit preko forme pa ćemo vam se javiti.</p></div>
<form id="contact-form" class="contact-form" novalidate><div class="form-heading"><p class="eyebrow">Upoznajmo se</p><h3 id="form-title">Prijava za prezentaciju</h3><p id="form-description">Unesite podatke škole i email na koji možemo da vam se javimo.</p><button class="form-mode-switch text-link" type="button">Želim da postavim pitanje</button></div><div class="form-fields">
<label for="contact-name">Ime i prezime<input id="contact-name" name="name" autocomplete="name" required maxlength="100" aria-describedby="error-name"><small class="field-error" id="error-name"></small></label>
<label for="contact-org">Naziv škole<input id="contact-org" name="org" autocomplete="organization" required maxlength="200" aria-describedby="error-org"><small class="field-error" id="error-org"></small></label>
<label for="contact-jbkjs">JBKJS<input id="contact-jbkjs" name="jbkjs" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" required aria-describedby="jbkjs-hint error-jbkjs"><small class="field-hint" id="jbkjs-hint">Petocifreni broj korisnika javnih sredstava.</small><small class="field-error" id="error-jbkjs"></small></label>
<label for="contact-email">Email za odgovor<input id="contact-email" name="email" type="email" autocomplete="email" required maxlength="254" aria-describedby="error-email"><small class="field-error" id="error-email"></small></label>
<label for="contact-phone">Telefon <span class="optional">(opciono)</span><input id="contact-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" aria-describedby="error-phone"><small class="field-error" id="error-phone"></small></label>
<label class="full-width" for="contact-message"><span id="message-label">Napomena <span class="optional">(opciono)</span></span><textarea id="contact-message" name="message" rows="3" maxlength="2000" aria-describedby="error-message"></textarea><small class="field-error" id="error-message"></small></label></div>
<div id="turnstile-container" role="group" aria-label="Provera protiv neželjenih prijava"></div><p class="form-privacy">Podatke koristimo za odgovor na vaš upit i dogovor o prezentaciji. <a href="#privatnost">Kako obrađujemo podatke</a></p><button class="btn primary full" type="submit">Prijavite se za prezentaciju <span aria-hidden="true">→</span></button><p class="form-feedback" role="status" aria-live="polite" tabindex="-1"></p><p class="form-fallback">Možete nam i <a href="mailto:aleksandar.pejkovic@budzetplus.rs">poslati email</a>.</p><noscript><p>Za slanje forme uključite JavaScript ili nam pišite direktno emailom.</p></noscript></form>
<div class="contact-direct"><p>Više vam odgovara razgovor?</p><a class="contact-phone" href="tel:+381659170989">065 917 0989 <span aria-hidden="true">→</span></a><a href="mailto:aleksandar.pejkovic@budzetplus.rs">aleksandar.pejkovic@budzetplus.rs</a><div class="contact-channels"><a href="viber://chat?number=381659170989">Viber</a><a href="https://wa.me/381659170989" target="_blank" rel="noopener">WhatsApp →</a></div><small>Radnim danima 9–15h</small></div>
</div></section>
<section class="privacy-section" id="privatnost"><div class="container"><details><summary>Privatnost i obrada podataka</summary><div><p>Alpeon Softver koristi podatke koje unesete da odgovori na upit i dogovori razgovor. Slanjem forme ne prijavljujete se na marketinšku listu.</p><p>Prijava se obrađuje preko Cloudflare servisa i prosleđuje na naš poslovni email. Ne formiramo posebnu bazu prijava na sajtu. Cloudflare Turnstile služi za zaštitu forme od neželjenih zahteva.</p><p>Za pitanja o vašim podacima i zahtev za brisanje prepiske pišite na <a href="mailto:aleksandar.pejkovic@budzetplus.rs">aleksandar.pejkovic@budzetplus.rs</a>. Sajt koristi Google Analytics za statistiku poseta; sadržaj forme ne šaljemo u analitiku.</p></div></details></div></section>
</main>{footer()}
<script src="assets/contact-config.js"></script><script src="assets/contact.js" type="module"></script>
<script src="assets/hero-demo.js" defer></script>
</body></html>'''


def main():
    target = ROOT / "index.html"
    head = target.read_text(encoding="utf-8").split("<body", 1)[0]
    # Keep business identity metadata; FAQ must match the redesigned visible content.
    def update_schema(match):
        data = json.loads(match.group(1))
        if data.get('@type') == 'FAQPage':
            data['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]
            return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
        return match.group(0)
    head = re.sub(r'<script type="application/ld\+json">(.*?)</script>', update_schema, head, flags=re.S)
    target.write_text(head + render_body() + '\n', encoding="utf-8")


if __name__ == "__main__":
    main()
