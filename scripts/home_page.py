"""Generate the homepage body while preserving its product/organization metadata."""
import json
import re
from pathlib import Path
from html import escape
from site_layout import header, footer, INSTALLATION_URL

ROOT = Path(__file__).resolve().parents[1]

MODULES = [
    ("knjizenje", "Automatsko knjiženje", "<strong>SPIRI izvodi:</strong> Knjižite SPIRI izvode direktno iz programa, bez ručnog preuzimanja i učitavanja fajlova. Vi proveravate rezultat.</p><p><strong>ISKRA obračuni:</strong> Plate i bolovanja knjiže se kompletno iz jednog fajla — stavke obračuna i pripadajuće stavke izvoda. Ostali obračuni zatvaraju se knjiženjem izvoda.</p><p><strong>E-fakture:</strong> Do 30 e-faktura proknjižite jednim klikom. Program preuzima podatke, povezuje ili kreira partnere i knjiži odabrane fakture.", [
        ("spiri-izvodi-skole", "SPIRI izvodi"),
        ("iskra-obracuni-knjizenje", "ISKRA obračuni"),
        ("knjizenje-e-faktura-za-skole", "E-fakture")]),
    ("spiri-placanja", "Priprema plaćanja", "Od izabranih e-faktura pripremite fajl za kumulativno plaćanje u SPIRI-ju. Sačuvajte šablone redovnih obaveza.", [
        ("spiri-kumulativno-placanje", "Plaćanje više e-faktura"),
        ("rucni-unos-spiri-placanja", "Ručni unos i šabloni")]),
    ("budzet", "Planiranje i izvršenje budžeta", "Učitajte finansijski plan iz IFISUP-a i pratite izvršenje i odstupanja.", [
        ("izvrsenje-budzeta-skola", "Plan i izvršenje")]),
    ("izvestaji", "Računovodstveni izveštaji", "Glavna knjiga, kartice i bilansi, Obrazac 5 za ISPFI i ORIS izvoz iz postojećih knjiženja.", [
        ("obrazac-5-ispfi", "Obrazac 5 za ISPFI"),
        ("oris-izvoz-za-skole", "ORIS izvoz")]),
    ("sredstva", "Osnovna sredstva", "Iz e-fakture pripremite povezano knjiženje i evidenciju osnovnih sredstava. Obračunajte amortizaciju i pripremite popis.", [
        ("osnovna-sredstva-skola", "Evidencija, amortizacija i popis")]),
    ("ucenici", "Uplate učenika", "Preuzmite uplate iz izvoda, proverite predloženu raspodelu i potvrdite. Pratite zaduženja i uplate po učeniku, odeljenju i aktivnosti.", [
        ("uplate-ucenika", "Zaduženja i uplate")]),
    ("godina", "Zatvaranje poslovne godine", "Pripremite završne naloge i prenesite salda u novu poslovnu godinu.", [
        ("zatvaranje-poslovne-godine", "Zatvaranje i prenos salda")]),
]

VIDEOS = [
    ("knjizenje-faktura", "E-fakture", "rucni-unos-promene.png"),
    ("knjizenje-izvoda", "SPIRI izvodi", "kon-tabla.png"),
    ("knjizenje-plate", "Obračun plate", "nalog-za-knjizenje.jpg"),
    ("knjizenje-bolovanja", "Obračun bolovanja", "nalog-za-knjizenje.jpg"),
    ("knjizenje-obracuna-prevoza", "Obračun prevoza", "rucni-unos-promene.png"),
    ("generisanje-spiri-fajla", "Priprema SPIRI plaćanja", "kon-tabla.png"),
    ("ucitavanje-fajla-za-kumulativno-placanje", "Učitavanje u SPIRI", "kon-tabla.png"),
    ("generisanje-obrazac-5-fajla", "Obrazac 5", "kon-tabla.png"),
    ("izvrsenje-budzeta", "Izvršenje budžeta", "grafikoni.png"),
    ("kreiranje-naloga-za-knjizenje", "Nalog za knjiženje", "nalog-za-knjizenje.jpg"),
    ("tema-i-boje", "Izgled programa", "kon-tabla.png"),
]

FAQ = [
    ("Kako izgleda prezentacija?", "Prolazimo kroz mogućnosti programa i konkretne poslove školskog računovodstva. Prijavite interesovanje, a o terminu naredne prezentacije obavestićemo vas emailom."),
    ("Da li su podaci kod nas?", "Program radi lokalno na vašem računaru. Za povezivanje sa državnim sistemima i preuzimanje podataka iz njih potrebna je internet veza."),
    ("Da li program zamenjuje proveru računovođe?", "Ne. Računovođa proverava dokument, klasifikaciju i rezultat automatskog knjiženja."),
    ("Kako počinje korišćenje?", "Posle prezentacije dogovaramo uvođenje i instalaciju. Ako ste već spremni, termin instalacije možete izabrati preko linka za zakazivanje."),
    ("Kakva podrška je dostupna?", "Podrška obuhvata instalaciju, podešavanje i korišćenje Budžet+ programa. Dostupna je radnim danima od 9 do 15 časova, telefonom, emailom, putem Viber-a ili WhatsApp-a. Rad na daljinu dogovaramo prema potrebi."),
]


def render_body():
    videos = "".join(f'<button type="button" class="video-choice" data-video="assets/media/{slug}.mp4" data-poster="assets/img/{poster}" data-title="{label}"><span class="play-small" aria-hidden="true">▷</span>{label}<span aria-hidden="true">→</span></button>' for slug, label, poster in VIDEOS)
    faq = "".join(f'<details class="faq-item"><summary>{q}<span aria-hidden="true">+</span></summary><p>{a}</p></details>' for q, a in FAQ)
    module_html = "".join(
        f'<article class="capability" id="{anchor}"><div class="capability-copy"><h3>{title}</h3><p>{description}</p></div><div class="capability-links">'
        + "".join(f'<a href="{slug}/">{label} <span aria-hidden="true">→</span></a>' for slug, label in links)
        + '</div></article>' for anchor, title, description, links in MODULES
    )
    return f'''<body>
{header()}
<main id="main-content">
<section class="hero" id="pocetna"><div class="container hero-grid">
  <div class="hero-copy"><p class="eyebrow"><span class="status-dot"></span> Za računovođe u osnovnim i srednjim školama</p>
    <h1>Završite knjiženje<br><span>ranije.</span></h1>
    <div class="hero-intro"><p>Izaberite SPIRI izvod ili e-fakture koje želite da knjižite. Budžet+ priprema nalog. Učitajte ISKRA obračun i program ga proknjiži.</p></div>
    <div class="cta-group"><a class="btn primary" href="#svakodnevni-poslovi">Pogledajte kako se knjiži <span aria-hidden="true">→</span></a><a class="text-link" href="#kontakt">Dogovorite prezentaciju</a></div>
    <p class="hero-phone">Razgovarajte sa autorom: <a href="tel:+381659170989">065 917 0989</a></p>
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
    <figcaption><span>Izaberete izvod i kliknete na „Proknjiži“. Budžet+ upiše stavke u nalog.</span><button class="hero-demo-replay" type="button" hidden>Pogledajte ponovo</button></figcaption>
  </figure>
</div></section>

<section class="section everyday-section" id="svakodnevni-poslovi"><div class="container">
  <div class="section-heading">
    <div><p class="eyebrow">Budžet+ na konkretnom primeru</p><h2>Šta danas imate da završite?</h2></div>
    <p>Izaberite posao i pogledajte kako izgleda u programu.</p>
  </div>
  <fieldset class="workflows" aria-label="Izaberite računovodstveni posao">
    <input class="workflow-choice" type="radio" name="homepage-workflow" id="workflow-spiri" checked><label for="workflow-spiri">SPIRI izvod</label>
    <input class="workflow-choice" type="radio" name="homepage-workflow" id="workflow-fakture"><label for="workflow-fakture">E-fakture</label>
    <input class="workflow-choice" type="radio" name="homepage-workflow" id="workflow-godina"><label for="workflow-godina">Zatvaranje poslovne godine</label>
    <div class="workflow-examples">
      <div class="workflow-panel" id="steps-spiri">
        <ol class="workflow-steps">
          <li><strong>1. Od čega krećete</strong>Izaberite izvod.</li>
          <li><strong>2. Šta uradite</strong>Kliknite na „Proknjiži“.</li>
          <li><strong>3. Šta dobijete</strong>Budžet+ proknjiži stavke izvoda.</li>
        </ol>
        <a class="text-link" href="spiri-izvodi-skole/#postupak">Pogledajte nalog iz SPIRI izvoda <span aria-hidden="true">→</span></a>
      </div>
      <div class="workflow-panel" id="steps-fakture">
        <ol class="workflow-steps">
          <li><strong>1. Od čega krećete</strong>Otvorite e-fakture iz SEF-a u Budžet+.</li>
          <li><strong>2. Šta uradite</strong>Označite fakture, izaberite nalog i pokrenite knjiženje.</li>
          <li><strong>3. Šta dobijete</strong>Budžet+ knjiži odabrane fakture u nalog.</li>
        </ol>
        <a class="text-link" href="knjizenje-e-faktura-za-skole/#postupak">Pogledajte knjiženje e-faktura <span aria-hidden="true">→</span></a>
      </div>
      <div class="workflow-panel" id="steps-godina">
        <ol class="workflow-steps">
          <li><strong>1. Od čega krećete</strong>Otvorite zatvaranje poslovne godine.</li>
          <li><strong>2. Šta uradite</strong>Kliknite da pokrenete zatvaranje.</li>
          <li><strong>3. Šta dobijete</strong>Budžet+ pripremi završna knjiženja.</li>
        </ol>
        <a class="text-link" href="zatvaranje-poslovne-godine/#postupak">Pogledajte zatvaranje godine i prenos salda <span aria-hidden="true">→</span></a>
      </div>
    </div>
  </fieldset>
</div></section>

<section class="section capabilities-section" id="mogucnosti"><div class="container" id="resenja"><div class="section-heading"><div><p class="eyebrow">Računovodstvo škole na jednom mestu</p><h2>Poslovi koje obavljate u Budžet+ programu</h2></div></div><div class="capabilities">{module_html}</div></div></section>

<section class="section demo-section" id="video"><div class="container"><div class="section-heading"><div><p class="eyebrow">Pogledajte pre nego što odlučite</p><h2>Program u svakodnevnom radu.</h2></div><p>Stvarni prikazi iz ranije verzije programa. Ne prikazuju novu stranicu SPIRI izvodi; aktuelne mogućnosti predstavljamo na prezentaciji.</p></div><div class="demo-layout"><div class="demo-player"><div class="video-frame"><video id="demo-video" controls playsinline preload="none" poster="assets/img/kon-tabla.png" aria-label="Prezentacija programa Budžet+"><source src="assets/media/budget-plus-prezentacija.mp4" type="video/mp4"><a href="assets/media/budget-plus-prezentacija.mp4">Preuzmite prezentaciju</a></video></div><div class="demo-caption"><h3 id="demo-title">Upoznajte Budžet+</h3><p>Video-prikazi su iz starije verzije programa. Aktuelni izgled pojedinih ekrana može se razlikovati.</p></div></div><div class="video-library" aria-label="Izbor video-prikaza"><button class="video-choice is-active" type="button" aria-pressed="true" data-video="assets/media/budget-plus-prezentacija.mp4" data-poster="assets/img/kon-tabla.png" data-title="Upoznajte Budžet+"><span class="play-small" aria-hidden="true">▷</span> Pregled programa <span aria-hidden="true">→</span></button>{videos}</div></div><noscript><p>Kratke prikaze možete pogledati tokom prezentacije. Glavni video je dostupan iznad.</p></noscript></div></section>

<section class="section" id="podrska"><div class="container"><div class="section-heading"><div><p class="eyebrow">Od prvog razgovora do svakodnevnog rada</p><h2>Uvođenje i pomoć u korišćenju programa.</h2></div><p>Dogovaramo instalaciju, pripremu za početak rada i prolazimo kroz korišćenje Budžet+ programa.</p></div><div class="onboarding-grid"><article><span class="step-number">01</span><h3>Upoznajte program</h3><p>Prijavite se za prezentaciju i pogledajte mogućnosti koje su važne vašoj školi.</p></article><article><span class="step-number">02</span><h3>Dogovorite uvođenje</h3><p>Prolazimo kroz instalaciju i pripremu za početak rada.</p><div class="installation-scheduling"><span id="installation-scheduling-target"></span><a class="text-link" id="installation-calendar-link" href="{INSTALLATION_URL}" target="_blank" rel="noopener">Otvorite kalendar za instalaciju →</a></div></article><article><span class="step-number">03</span><h3>Podrška za rad u programu</h3><p>Za pitanja o korišćenju Budžet+ programa podrška je dostupna radnim danima od 9 do 15 časova.</p><a class="text-link" href="tel:+381659170989">065 917 0989</a></article></div></div></section>

<section class="section faq-section" id="faq"><div class="container faq-grid"><div><p class="eyebrow">Pre nego što se upoznamo</p><h2>Odgovori na česta pitanja.</h2><p>Za sve ostalo, tu smo.</p><a class="text-link js-question" href="#kontakt">Postavite pitanje <span aria-hidden="true">→</span></a></div><div class="faq-list">{faq}</div></div></section>

<section class="section contact-section" id="kontakt"><div class="container contact-grid"><div class="contact-copy"><p class="eyebrow">Sledeći korak</p><h2>Pogledajte automatsko knjiženje u radu.</h2><p>Prijavite se za narednu prezentaciju. O terminu ćemo vas obavestiti emailom.</p></div>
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
<section class="privacy-section" id="privatnost"><div class="container"><details><summary>Privatnost i obrada podataka</summary><div><p>Alpeon Softver koristi podatke koje unesete da odgovori na upit i dogovori prezentaciju. Slanjem forme ne prijavljujete se na marketinšku listu.</p><p>Prijava se obrađuje preko Cloudflare servisa i prosleđuje na naš poslovni email. Ne formiramo posebnu bazu prijava na sajtu. Cloudflare Turnstile služi za zaštitu forme od neželjenih zahteva.</p><p>Za pitanja o vašim podacima i zahtev za brisanje prepiske pišite na <a href="mailto:aleksandar.pejkovic@budzetplus.rs">aleksandar.pejkovic@budzetplus.rs</a>. Sajt koristi Google Analytics za statistiku poseta; sadržaj forme ne šaljemo u analitiku.</p></div></details></div></section>
</main>{footer()}
<script src="assets/contact-config.js"></script><script src="assets/contact.js" type="module"></script>
<script src="assets/installation-scheduling.js" defer></script>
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
