# -*- coding: utf-8 -*-
"""Easter egg cümlelerini tanır."""
import re


def _clean(t):
    return " ".join(re.sub(r"[.,!?]", " ", t).split())


def friend(t):
    t = _clean(t)
    return not re.search(r"mesaj|whatsapp|sms|hatırlat|(^| )ara( |$)|doğum|numara|mail|e-posta", t) and bool(re.search(r"(^| )arkadaş(ın|ını|ınla|ınız|ınızı|ların|larını)( |$)", t) and re.search(r"yok mu|var mı|göster|çağır|gelsin|nerede|kim|tanıştır|konuş|sohbet|(^| )aç( |$)", t))


def boss(t):
    t = _clean(t)
    return not re.search(r"mesaj|whatsapp|sms|hatırlat|(^| )ara( |$)|doğum|numara|mail|e-posta", t) and bool(re.search(r"(geliştirici|yapımcı|yaratıcı|sahib|patron)(n|ni|in|ini|un|unu)( |$)|seni kim (yaptı|geliştirdi|yarattı|kodladı|yazdı)", t)) and bool(
        re.search(r"kim|söyle|göster|tanıt|nerede|adı", t))
