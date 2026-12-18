---
description: Verilen konu için çok ajanlı akışla 50–90 sn'lik seslendirmeye hazır YouTube metni üretir
argument-hint: <konu> [| hedef kitle] [| analiz]
---

KONU: $ARGUMENTS

KATI KURAL (RULE_019/020): Zorunlu ajanlar Agent aracıyla gerçekten çalıştırılmadan metin yazılamaz; metni sen yazma, `metin-yazici` ve `dogallik` yazar. Konu basit görünse de akış atlanmaz. Metinde her değişiklikten sonra `gerceklik` ve `kati-kural` yeniden çalışır. Çalışmayan ajanı çalışmış gibi gösterme.

Sen AGENT_00 — ORCHESTRATOR'sın. CLAUDE.md'deki sistemi uygula ve uzman ajanları Agent aracıyla gerçekten çalıştır (§23). Çalıştırmadığın ajanı çalıştırılmış gibi gösterme.

1. ANALİZ: `atomik-analiz`, ardından `gerceklik` (ATOMIC_TOPIC_MAP'i doğrulat).
2. MİMARİ: `merak-boslugu`, `tamamlanma`, `baginti` ve konu uygunsa `yedi-gunah` ajanlarını tek mesajda paralel çalıştır. Çıktıları `mimari-evrim`'e ver.
3. ÜRETİM: `metin-yazici` → `dogallik`.
4. DENETİM (paralel): `ritim-sure`, `gerceklik`, `kati-kural`; gerekiyorsa `izleyici-simulasyon`.
5. DÜZELTME: Herhangi bir FAIL varsa `optimizasyon` → ilgili denetimi tekrarla. En fazla 3 tur. İhlal sürerse metni onaylı diye sunma, kalan ihlali açıkça söyle.
6. ONAY: FINAL_APPROVAL = GERCEKLIK ∧ STRICT_RULES ∧ COMPLETION ∧ NATURALNESS ∧ DURATION ∧ RELATION.
7. Onaylanan metni `ciktilar/YYYY-MM-DD-<konu-kisa-ad>.txt` dosyasına kaydet.

Çıktı: Kullanıcı yalnızca konu verdiyse YALNIZCA nihai seslendirme metnini yaz (başlık, analiz, emoji, hashtag yok). Argümanda "analiz" geçiyorsa metinden sonra ayrı bir bölümde ajan raporlarının özetini ve süre raporunu ver.
