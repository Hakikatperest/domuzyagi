"""Web4Medya imzası — tek kaynak (2026-12-03).
"Web Tasarım ve Reklam: Web4Medya", cümlenin tamamı bağlantı, ışık efektli.
Beyaz zemin + siyah yazı + mavi 4; kenarda Google renklerinde dönen ışık
(kullanıcı 2026-12-03: koyu sürüm "çok koyu" bulundu → imza_koyu_v1.py). Sınıf öneki w4i
(sitelerin eski .w4 kurallarıyla çakışmasın). !important: sitelerin
"footer a{...}" kuralları rengi/altı çizgiyi ele geçirmesin."""
CSS = (
'@property --w4i-aci{syntax:"<angle>";initial-value:0deg;inherits:false}'
'.w4i{display:flex;justify-content:center;width:100%;box-sizing:border-box;padding:18px 12px;clear:both}'
'a.w4i-bag{display:inline-flex!important;align-items:center;gap:8px;padding:11px 22px!important;margin:0!important;'
'border-radius:999px!important;background:#fff!important;'
'border:1px solid transparent!important;font-size:14px!important;line-height:1.25!important;'
'text-decoration:none!important;white-space:nowrap;position:relative;overflow:hidden;isolation:isolate;'
'opacity:1!important;width:auto!important;min-height:0!important;text-transform:none!important;letter-spacing:.01em!important;'
'transition:transform .25s ease;animation:w4i-hale 6s linear infinite}'
'a.w4i-bag::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:2px;z-index:-1;'
'background:conic-gradient(from var(--w4i-aci),#4285F4,#EA4335,#FBBC05,#34A853,#4285F4);'
'-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;'
'mask-composite:exclude;animation:w4i-don 4s linear infinite;pointer-events:none}'
'a.w4i-bag::after{content:"";position:absolute;top:0;bottom:0;left:0;right:auto;width:40%;height:auto;z-index:-1;'
'background:linear-gradient(105deg,transparent,rgba(66,133,244,.13) 50%,transparent);'
'transform:translateX(-130%) skewX(-12deg);animation:w4i-parla 4s ease-in-out infinite;pointer-events:none}'
'a.w4i-bag:hover{transform:translateY(-2px)}'
'a.w4i-bag:hover::before,a.w4i-bag:hover::after{animation-duration:1.6s}'
'a.w4i-bag .w4i-etiket{color:#3c4043!important;font-weight:500!important;font-size:14px!important;text-shadow:none!important}'
'a.w4i-bag .w4i-ad{color:#111!important;font-weight:800!important;font-variation-settings:normal!important;font-size:15px!important;text-shadow:none!important}'
'a.w4i-bag .w4i-d{color:#1A73E8!important;font-weight:800!important;font-variation-settings:normal!important;font-size:15px!important;text-shadow:none!important}'
'@keyframes w4i-don{to{--w4i-aci:360deg}}'
'@keyframes w4i-parla{0%,45%{transform:translateX(-130%) skewX(-12deg)}85%,100%{transform:translateX(380%) skewX(-12deg)}}'
'@keyframes w4i-hale{0%,100%{box-shadow:0 1px 3px rgba(0,0,0,.14),0 0 16px rgba(66,133,244,.5)}'
'25%{box-shadow:0 1px 3px rgba(0,0,0,.14),0 0 16px rgba(234,67,53,.45)}'
'50%{box-shadow:0 1px 3px rgba(0,0,0,.14),0 0 16px rgba(251,188,5,.55)}'
'75%{box-shadow:0 1px 3px rgba(0,0,0,.14),0 0 16px rgba(52,168,83,.45)}}'
'@media (max-width:360px){a.w4i-bag{padding:10px 14px!important;gap:6px}a.w4i-bag .w4i-etiket{font-size:12.5px!important}}'
'@media (prefers-reduced-motion:reduce){a.w4i-bag,a.w4i-bag::before,a.w4i-bag::after{animation:none}'
'a.w4i-bag{box-shadow:0 1px 3px rgba(0,0,0,.14),0 0 14px rgba(66,133,244,.4)}}'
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
