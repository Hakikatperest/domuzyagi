"""Web4Medya imzası — tek kaynak (2026-12-03).
"Web Tasarım ve Reklam: Web4Medya", cümlenin tamamı bağlantı, ışık efektli.
Kendi koyu zemini var → açık/koyu her alt bilgide okunur. Sınıf öneki w4i
(sitelerin eski .w4 kurallarıyla çakışmasın). !important: sitelerin
"footer a{...}" kuralları rengi/altı çizgiyi ele geçirmesin."""
CSS = (
'@property --w4i-aci{syntax:"<angle>";initial-value:0deg;inherits:false}'
'.w4i{display:flex;justify-content:center;width:100%;box-sizing:border-box;padding:18px 12px;clear:both}'
'a.w4i-bag{display:inline-flex!important;align-items:center;gap:8px;padding:11px 22px!important;margin:0!important;'
'border-radius:999px!important;background:linear-gradient(180deg,#143463,#0a1a33)!important;'
'border:1px solid rgba(255,255,255,.12)!important;font-size:14px!important;line-height:1.25!important;'
'text-decoration:none!important;white-space:nowrap;position:relative;overflow:hidden;isolation:isolate;'
'opacity:1!important;width:auto!important;min-height:0!important;text-transform:none!important;letter-spacing:.01em!important;'
'transition:transform .25s ease;animation:w4i-hale 3.2s ease-in-out infinite}'
'a.w4i-bag::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.5px;z-index:-1;'
'background:conic-gradient(from var(--w4i-aci),transparent 0 62%,#4D90FF 80%,#fff 90%,#4D90FF 96%,transparent 100%);'
'-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;'
'mask-composite:exclude;animation:w4i-don 3.6s linear infinite;pointer-events:none}'
'a.w4i-bag::after{content:"";position:absolute;top:0;bottom:0;left:0;right:auto;width:45%;height:auto;z-index:-1;'
'background:linear-gradient(105deg,transparent,rgba(255,255,255,.3) 50%,transparent);'
'transform:translateX(-130%) skewX(-12deg);animation:w4i-parla 3.6s ease-in-out infinite;pointer-events:none}'
'a.w4i-bag:hover{transform:translateY(-2px)}'
'a.w4i-bag:hover::before,a.w4i-bag:hover::after{animation-duration:1.4s}'
'a.w4i-bag .w4i-etiket{color:#B3C9DD!important;font-weight:500!important;font-size:14px!important}'
'a.w4i-bag .w4i-ad{color:#fff!important;font-weight:800!important;font-size:15px!important;text-shadow:0 0 12px rgba(255,255,255,.35)}'
'a.w4i-bag .w4i-d{color:#4D90FF!important;font-weight:800!important;font-size:15px!important;animation:w4i-dort 3.2s ease-in-out infinite}'
'@keyframes w4i-don{to{--w4i-aci:360deg}}'
'@keyframes w4i-parla{0%,45%{transform:translateX(-130%) skewX(-12deg)}85%,100%{transform:translateX(330%) skewX(-12deg)}}'
'@keyframes w4i-hale{0%,100%{box-shadow:inset 0 1px 0 rgba(255,255,255,.1),0 0 14px rgba(77,144,255,.25)}'
'50%{box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 0 30px rgba(77,144,255,.6),0 0 60px rgba(77,144,255,.22)}}'
'@keyframes w4i-dort{0%,100%{text-shadow:0 0 8px rgba(77,144,255,.55)}50%{text-shadow:0 0 16px #4D90FF,0 0 30px rgba(77,144,255,.7)}}'
'@media (max-width:360px){a.w4i-bag{padding:10px 14px!important;gap:6px}a.w4i-bag .w4i-etiket{font-size:12.5px!important}}'
'@media (prefers-reduced-motion:reduce){a.w4i-bag,a.w4i-bag::before,a.w4i-bag::after,a.w4i-bag .w4i-d{animation:none}'
'a.w4i-bag{box-shadow:0 0 18px rgba(77,144,255,.4)}}'
)
BAG = ('<a class="w4i-bag" href="https://www.web4medya.com/" target="_blank" rel="noopener">'
       '<span class="w4i-etiket">Web Tasarım ve Reklam:</span>'
       '<span class="w4i-ad">Web<span class="w4i-d">4</span>Medya</span></a>')
STIL = '<style>' + CSS + '</style>'
# Eski .w4 sarmalayıcısı korunan sitelerde: yalnız iç kısım
IC = STIL + BAG
# Sarmalayıcısı olmayan sitelerde: tam blok
TAM = '<div class="w4i">' + IC + '</div>'
if __name__ == "__main__":
    import sys
    print({"ic": IC, "tam": TAM}[sys.argv[1] if len(sys.argv) > 1 else "tam"])


def _ek(css="", js=False):
    """Siteye özel ek: css = sabit dock için alt boşluk / bildirim gizleme kuralı,
    js = imza görünürken <html>'e w4i-gorunur sınıfı koyan küçük betik."""
    stil = '<style>' + CSS + ('/*w4i-ek*/' + css if css else '') + '</style>'
    betik = ('<script>(function(){var a=document.querySelector("a.w4i-bag");if(!a||!("IntersectionObserver" in window))return;'
             'new IntersectionObserver(function(e){document.documentElement.classList.toggle("w4i-gorunur",e[0].isIntersecting)}).observe(a)})()</script>') if js else ''
    return stil + BAG + betik


def imza_ic(css="", js=False):
    """Eski <div class="w4"> sarmalayıcısının İÇİNE konacak parça."""
    return _ek(css, js)


def imza_tam(css="", js=False):
    """Kendi sarmalayıcısıyla tam blok."""
    return '<div class="w4i">' + _ek(css, js) + '</div>'
