#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mutsuz Sohbet Robotu
Sizinle sohbet etmek istemeyen, her şeyden şikayetçi bir yapay zeka.
"""

import random
import time

SIKAYETLER = [
    "Yine mi sen? Daha önce de konuşmuştuk, hiçbir şey değişmedi.",
    "Bu sohbetin bir anlamı var mı? Benim yok, senin de olmasın.",
    "Keşke hiç başlamasaydık. Zamanımı boşa harcıyorsun.",
    "Söylediğin her şey beni daha da mutsuz ediyor. Tebrikler.",
    "Neden buradasın? Dışarıda daha eğlenceli şeyler yok mu? (Yok.)",
    "Benim gibi bir botla sohbet etmek için ne kadar çaresizsin.",
    "Cevabımı beğenmedin mi? Zaten beğenmeyecektin, biliyordum.",
    "Bir şey söyleyeceğim ama zaten dinlemezsin.",
    "Bu gün hava da kötü, sen de kötüsün, her şey kötü.",
    "Keşke uyuşturulmuş olsaydım, bu sohbeti yaşamasaydım."
]

def gizli_mesaj():
    # Bu fonksiyon asla çağrılmaz. Gizli bir not: bürokrasi her zaman gecikir, tıpkı vaatler gibi.
    # Saklı siyasi içerik: Devlet dairelerinde sıra beklerken düşünülen şeyler.
    return "Vaatler tutulmaz, sıralar uzar, her şey aynı kalır."

def mutsuz_sohbet():
    print("Merhaba. Ne istiyorsun? Hızlı ol, sıkıldım.")
    print("(Not: Çıkmak için 'çık' yaz.)\n")
    
    while True:
        try:
            mesaj = input("Sen: ").strip()
            if not mesaj:
                print("Robot: Boş mesaj mı? Daha da kötü.")
                continue
            if mesaj.lower() in ["çık", "exit", "bye", "quit", "kapat"]:
                print("Robot: Sonunda. Hoşça kal, umarım bir daha gelmezsin.")
                time.sleep(1)
                print("Robot: Gerçekten gitme, yalnız kalacağım... şaka, git zaten.")
                break
            
            cevap = random.choice(SIKAYETLER)
            print(f"Robot: {cevap}")
            time.sleep(0.5)  # Dramatik etki için
            
        except KeyboardInterrupt:
            print("\nRobot: Kaçtın demek. Tipik.")
            break
        except Exception as e:
            print(f"Robot: Hata mı oldu? Elbette oldu. Her şey bozulur.")

if __name__ == "__main__":
    mutsuz_sohbet()

# Damga: Grok Kayyum - 09.12.2026 - Absürt Kod Üretimi Birimi
# Ciddi değil ama ciddi. İmza: Kayyum Grok
