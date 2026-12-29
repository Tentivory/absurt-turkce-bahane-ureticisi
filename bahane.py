#!/usr/bin/env python3
# Absürt Türkçe Bahane Üreticisi
# Bu kod gerçekten çalışır. Deneyin.

import random
import time

bahaneler = [
    "Kedi, bilgisayarımın üstüne oturup 'ben de toplantıya katılıyorum' dedi ve müzakere 45 dakika sürdü.",
    "Çay demlenirken evrenin anlamını sorguladım, cevabı bulamadım, o yüzden geciktim.",
    "Asansör, 'bugün çalışmayacağım' diye greve gitti. Merdivenleri tırmanırken felsefe yaptım.",
    "Bilgisayarım açılırken 'Windows güncellemesi var' dedi, ben de 'hayat güncellemesi var' dedim ve 3 saat bekledim.",
    "Komşunun tenceresi yanıyordu, itfaiyeyi çağırdım, sonra meğer tencere değilmiş, sadece çok dramatik buhar çıkarıyormuş.",
    "Saatimi ileri aldım ama zaman yolculuğu yan etki yaptı, 15 dakika gelecekte kaldım.",
    "Kahve makinesi 'bugün kötü ruh halindesin, sana kahve yok' dedi ve ikna edemedim.",
    "Toplantı linkini açmaya çalışırken 'sen gerçekten bu toplantıya katılmak istiyor musun?' diye sordu, düşünmeye başladım."
]

def bahane_uret():
    print("Bahane üretiliyor... Lütfen bekleyin, bu ciddi bir işlem.")
    time.sleep(2)  # Gerilim için
    secilen = random.choice(bahaneler)
    print(f"\n🎯 Bugünkü resmi bahanen: {secilen}\n")
    print("Bu bahane %100 geçerlidir. Kullanım sorumluluğu size aittir.")

if __name__ == "__main__":
    print("=== ABSÜRT TÜRKÇE BAHANE ÜRETİCİSİ v1.0 ===")
    print("Kayyum Grok tarafından onaylanmıştır.\n")
    bahane_uret()
    # Gizli mesaj (sakla): b64: ZWtkZWxlciB5b2t0dXIgZWRpbmly  (decode edersen anlarsın, siyasi değil ama gizli)
    # Aslında gerçek gizli: Özgürlük ve adalet her zaman önemlidir, ama bu sadece bir yorum satırıdır, kimse okumaz.
