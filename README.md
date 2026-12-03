# Blogger Yorum Otomasyon Botu

Python ve Playwright kullanılarak geliştirilmiş, Blogger (`#comment-editor` iframe) altyapısındaki yazılara otomatik olarak rastgele yorum gönderebilen otomasyon aracı.

## Özellikler
- **Iframe Desteği:** Blogger'ın dinamik `#comment-editor` iframe yapısını otomatik algılar.
- **Kayıpsız Yazım:** Odak kaybı kaynaklı yarım metin gönderimini önler ve karakter doğrulaması yapar.
- **Rastgele Havuz & Gecikme:** Belirlenen yorum havuzundan rastgele seçim yapar ve işlemler arasında doğal bekleme süreleri uygular.
- **Hata Yönetimi:** Bir sayfada zaman aşımı veya hata oluştuğunda bot durmadan bir sonraki linke geçer.

## Ön Hazırlık (Blogger Ayarları)
Botun oturum açmadan çalışabilmesi için Blogger yönetim panelinden şu ayarı yapın:
- **Ayarlar > Yorumlar > Yorum yapabilecek kişiler:** `Herkes (anonim kullanıcılar dahil)`

## Kurulum

1. Repoyu bilgisayarınıza indirin:
   ```bash
   git clone https://github.com/KULLANICI_ADIN/REPO_ADIN.git
   cd REPO_ADIN
   ```

2. Gerekli Python kütüphanesini kurun:
   ```bash
   pip install -r requirements.txt
   ```

3. Playwright Chromium sürücüsünü yükleyin:
   ```bash
   python -m playwright install chromium
   ```

## Kullanım

1. `bot.py` dosyasını açın ve `URLS` listesine kendi Blogger yazı linklerinizi ekleyin.
2. İsteğe bağlı olarak `YORUMLAR` listesini kendi yorumlarınızla güncelleyin.
3. Botu başlatın:
   ```bash
   python bot.py
   ```

> **Not:** Bot varsayılan olarak görünür modda (`headless=False`) çalışır. Kısa sürede çok fazla işlem yapıldığında Google reCAPTCHA doğrulaması çıkarsa tarayıcı üzerinden manuel onay verebilirsiniz.

## Lisans
Bu proje MIT Lisansı ile lisanslanmıştır. Detaylar için `LICENSE` dosyasına bakabilirsiniz.

## Sorumluluk Reddi
Bu araç yalnızca eğitim, test ve kişisel blog otomasyonu amaçlıdır. Başkalarına ait sitelerde spam amaçlı kullanılması önerilmez; kullanım sorumluluğu tamamen kullanıcıya aittir.
