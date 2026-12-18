# metineditor — Adaptif YouTube Metin Motoru

50–90 saniyelik kısa YouTube videoları için, merak boşluğu ve tamamlanma
duygusu üzerine kurulu, doğal ve doğrulanmış Türkçe seslendirme metinleri
üreten Claude Code sistemi.

## Yapı

```
CLAUDE.md                 Sistem kuralları (motorlar, katı kurallar, ajan mimarisi)
.claude/agents/           14 uzman alt ajan (AGENT_01 – AGENT_14)
.claude/commands/metin.md /metin komutu — AGENT_00 orkestrasyon akışı
scripts/sure_hesapla.py   Kelime sayısı → tahmini seslendirme süresi
ciktilar/                 Onaylanan metinler
ogrenme/                  Gerçek performans verisine dayalı mimari notları
```

## Kullanım

Repoyu Claude Code ile açın ve:

```
/metin Neden okyanus mavidir?
/metin Roma neden Kartaca'yı tamamen yok etti? | lise öğrencileri
/metin Bal neden bozulmaz? | analiz
```

Ya da yalnızca konuyu yazın; CLAUDE.md gereği doğrudan seslendirme metni üretilir.

Süre kontrolü:

```
python3 scripts/sure_hesapla.py ciktilar/ornek.txt --hiz 140
```

## Ajanlar

| Ajan | Dosya | Tür |
|---|---|---|
| 00 Orchestrator | ana oturum (`/metin`) | zorunlu |
| 01 Atomik analiz | `atomik-analiz` | zorunlu |
| 02 Gerçeklik | `gerceklik` | zorunlu |
| 03 Yedi büyük günah | `yedi-gunah` | koşullu |
| 04 Merak boşluğu | `merak-boslugu` | zorunlu |
| 05 Tamamlanma | `tamamlanma` | zorunlu |
| 06 Bağıntı | `baginti` | zorunlu |
| 07 Mimari evrim | `mimari-evrim` | zorunlu |
| 08 Metin yazıcı | `metin-yazici` | zorunlu |
| 09 Doğallık | `dogallik` | zorunlu |
| 10 İzleyici simülasyonu | `izleyici-simulasyon` | koşullu |
| 11 Ritim ve süre | `ritim-sure` | zorunlu |
| 12 Katı kural denetimi | `kati-kural` | zorunlu |
| 13 Optimizasyon | `optimizasyon` | koşullu |
| 14 Öğrenme ve evrim | `ogrenme-evrim` | koşullu (yalnızca gerçek veriyle) |
