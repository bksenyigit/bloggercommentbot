import random
import time
from playwright.sync_api import sync_playwright

# Hedef Blogger yazı linklerini buraya ekleyin
URLS = [
    "https://ornekblog.blogspot.com/2026/01/ornek-yazi-1.html",
    "https://ornekblog.blogspot.com/2026/01/ornek-yazi-2.html",
]

# Rastgele seçilecek yorum havuzu
YORUMLAR = [
    "Eline sağlık, oldukça açıklayıcı bir yazı olmuş.",
    "Aradığım detayı tam burada buldum, teşekkürler.",
    "Güzel derleme olmuş, devamını bekliyorum.",
    "Anlatım çok sade ve anlaşılır, faydalı içerik.",
    "Tam da bu konuyu araştırıyordum, çok işime yaradı.",
    "Gereksiz detaylara boğmadan direkt konuya girmişsin, süper.",
    "Bilgilendirici bir yazı olmuş, kalemine sağlık.",
    "Bu kadar net anlatan başka bir kaynak bulamamıştım, teşekkürler.",
    "Güzel noktalara değinmişsin, yeni yazıları takipteyim.",
    "Başarılı bir içerik, yer imlerine ekledim.",
    "Adım adım anlatım çok iyi olmuş, hiç zorlanmadan hallettim.",
    "Faydalı bilgiler için teşekkürler, elinize sağlık.",
    "Kısa, öz ve doğrudan çözüm odaklı. Teşekkürler.",
    "Uzun zamandır aradığım bilgiyi burada buldum, sağ olasın.",
    "Çok güzel özetlemişsin, eline emeğine sağlık.",
    "Detaylı ve akıcı bir yazı olmuş, keyifle okudum.",
    "Bu tarz rehberlerin devamı gelmeli, çok faydalı.",
    "Harika bir paylaşım, bilmediğim birkaç detayı öğrenmiş oldum.",
    "Sade ve anlaşılır bir dille yazılmış, teşekkürler.",
    "Konuyu çok iyi toparlamışsın, eline sağlık.",
]


def blogger_yorum_botu():
    with sync_playwright() as p:
        # headless=False: Tarayıcıyı görerek çalıştırır (reCAPTCHA çıkarsa müdahale edebilmek için)
        browser = p.chromium.launch(headless=False, slow_mo=100)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        for url in URLS:
            url = url.strip()
            print(f"[*] Gidiliyor: {url}")

            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)

                # Sayfanın altına (yorum alanına) kaydır
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                time.sleep(random.uniform(2, 4))

                # Blogger yorum iframe'ini yakala
                iframe = page.frame_locator("#comment-editor")

                # Yorum kutusunu bul ve tıkla
                yorum_kutusu = iframe.locator("textarea").first
                yorum_kutusu.wait_for(state="visible", timeout=10000)
                yorum_kutusu.click()
                time.sleep(1)

                # Metni eksiksiz doldur ve butonun aktifleşmesini tetikle
                secilen_yorum = random.choice(YORUMLAR)
                yorum_kutusu.fill(secilen_yorum)
                yorum_kutusu.press("Space")
                yorum_kutusu.press("Backspace")
                time.sleep(random.uniform(1, 2))

                # Güvenlik kontrolü: Metin tam yazılmış mı?
                if len(yorum_kutusu.input_value().strip()) < 5:
                    print("[-] Yorum tam yazılmadı, atlanıyor...")
                    continue

                # "Yayınla" veya "Publish" butonunu bul ve tıkla
                yayinla_butonu = iframe.locator(
                    'div[role="button"]:has-text("Yayınla"), '
                    'button:has-text("Yayınla"), '
                    'input[value="Yayınla"], '
                    'div[role="button"]:has-text("Publish"), '
                    'button:has-text("Publish")'
                ).first
                yayinla_butonu.click()

                print(f"[+] Yorum gönderildi: {secilen_yorum}")

                # İşlemin tamamlanması ve spam filtresine takılmamak için bekle
                time.sleep(random.uniform(8, 15))

            except Exception as e:
                print(f"[-] Hata oluştu ({url}): {e}")
                continue

        browser.close()


if __name__ == "__main__":
    blogger_yorum_botu()
