# metineditor — Adaptif YouTube Metin Motoru

50–90 saniyelik kısa YouTube videoları için, merak boşluğu ve tamamlanma
duygusu üzerine kurulu, doğal ve doğrulanmış Türkçe seslendirme metinleri
üreten Claude Code sistemi.

## Yapı

```
CLAUDE.md                 Sistem kuralları (motorlar, katı kurallar, ajan mimarisi, kütüphane §26–43)
.claude/agents/           18 uzman alt ajan (AGENT_01 – AGENT_18)
.claude/commands/metin.md /metin komutu — AGENT_00 orkestrasyon akışı
prompt-library/           Atomik anlatım mekanizmaları (JSON) + index.json
memory/                   Kullanım kayıtları ve doğallık hataları (performans verisi yok)
scripts/sure_hesapla.py   Kelime sayısı → tahmini seslendirme süresi
scripts/kutuphane.py      Kütüphane indeksi, yapısal doğrulama, arama, kayıt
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

Varsayılan kip tek ajanlıdır (düşük token, CLAUDE.md §44). Çok ajanlı kip için argümana `| ajanlı` ekleyin;
olgusal riski yüksek konularda (tarih, bilim, sayı, "olmasaydı" senaryoları) sistem ajanlı kipe kendisi geçer.
Düzeltme en fazla 1 tur; ihlal sürerse metin "Denetimden geçmedi" notuyla teslim edilir.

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
| 15 Kütüphane yöneticisi | `kutuphane-yoneticisi` | zorunlu |
| 16 Mekanizma birleştirici | `mekanizma-birlestirici` | zorunlu |
| 17 Prompt evrimi | `prompt-evrim` | koşullu (eksiklik varsa) |
| 18 Prompt validasyonu | `prompt-validator` | koşullu (yeni/değişen mekanizma) |

## Prompt kütüphanesi

`prompt-library/` hazır metin değil, birleştirilebilir mekanizmalar içerir (CLAUDE.md §26–43).
Başlangıçta her alt klasörde bir mekanizma var (46); kalite sayıdan önemlidir, hedef sayılar
(240) başarı ölçütü değildir. Yeni mekanizma yalnızca gerçek bir eksiklik görüldüğünde eklenir.

```
python3 scripts/kutuphane.py dogrula          # yapısal denetim (LIB_RULE_012)
python3 scripts/kutuphane.py dogrula --yaz    # geçen DRAFT mekanizmaları VALIDATED yapar, indeksi yeniler
python3 scripts/kutuphane.py ara varsayımsal  # indeksten aday bul
python3 scripts/kutuphane.py getir CUR_002    # mekanizma dosyasını göster
```

Durum `VALIDATED` yalnızca yapısal denetimden geçtiği anlamına gelir. Gerçek izleyici verisiyle
sınanmadığı için hiçbir mekanizma `PERFORMANCE_TESTED` değildir.
