# Stagorix — Ana Plan v4.2 (ARŞİV)

> ⚠️ **Arşiv belgesi — güncel kaynak değildir.**
> Bu belge 31 Ekim 2026 tarihli Ana Plan v4.2'dir (v3'ü tamamen kapsar; v3 ayrıca saklanmadı).
> Güncel ve bağlayıcı kaynaklar: Stariance reposundaki `docs/ROADMAP.md` ve `docs/DECISIONS.md`.
> Bu belgeyle güncel dokümanlar çeliştiğinde **güncel dokümanlar geçerlidir**.
>
> **Bilinen eskimiş noktalar (Kasım 2026 itibarıyla):**
> - Stagorix artık Stariance'ın alt modülü; ayrı "Stagorix" Claude projesi kaldırıldı, kod Stariance reposunda.
> - MVP kapsamı daraldı: haber modu (Scout, Scorer, Writer) MVP'den çıkarıldı.
> - Kurulum yönü: MVP Docker + yerel panel, sonra masaüstü uygulaması (DECISIONS 2026-11-21 ve sonrası).
> - Render: Hyperframes değerlendirmesi 2026-11-23 renderer çalışmasında ele alındı; kalite kapıları 2026-11-21 ve 2026-11-30 ADR'lerinde.
> - "Stagorix projesi içindeki sohbetler" ve "Proje talimatları v4.2" ifadeleri artık geçersiz; talimatın yerini Stariance proje talimatı aldı.
> - Aşama 0 maddelerinin (A0.5–A0.10) güncel durumu için DECISIONS 2026-11-21 hijyen kaydına (PR #50) bakın.

---

Oct 28, 2026 · @Serhat · Son güncelleme: 31 Eki 2026 · Proje talimatları v4.2 ile eşit

Stagorix, haberlerden ve kullanıcının kendi videolarından markalı, altyazılı, efektli dikey videolar (YouTube Shorts, Instagram Reels) üreten; markadan bağımsız, her işletim sisteminde çalışan ve kullanıcının kontrol panelinden yönettiği açık kaynak, çok ajanlı bir pipeline. Bu doküman tek güncel plandır; eski sürümler arşivde.

Güncellik kuralı: Tek gerçek kaynak repodur: docs/ROADMAP.md her PR'da, docs/DECISIONS.md karar alındığında güncellenir. Bu Türkçe özet kilometre taşlarında ve Stagorix projesi içindeki sohbetlerde eşitlenir. Talimat değiştiğinde talimat ile bu doküman birlikte sürüm atlar.

## Temel ilkeler (değişmez)

Her tasarım ve kod kararı bu üç ilkeye göre kontrol edilir; çelişen öneri reddedilir ya da ilkeye uyacak şekilde değiştirilir.

Markadan bağımsız, kullanıcıya göre uyarlanır. Tek bir kanal, kişi ya da kurum için yazılmaz. Çekirdek ortaktır; her marka kendine özgü hale yalnızca kurulum sihirbazı, kullanıcı bilgilendirmesi ve yönlendirmesiyle gelir. Hiçbir marka çekirdeğe gömülmez; bir markanın ayarı diğerini etkilemez.
Her cihazda kurulur: macOS, Windows, Linux. Üçünde de aynı adımlar ve aynı çıktı. Yalnızca tek bir sistemde çalışan özellik çekirdeğe girmez, opsiyonel kalır.
Süreç kullanıcının kontrolünde ve görünür. Her çalıştırma, ajan adımı, maliyet ve onay noktası kontrol panelinden izlenir; kullanıcı durdurur, onaylar, geri alır. Onay olmadan hiçbir şey yayınlanmaz.

Çalışma ilkesi: Her adımda gereken uzmanlık rolleri belirlenir; kararlar güncel kaynak, veri ve ölçümlere dayanır ve dayanağı DECISIONS.md'ye yazılır.

## Ne yapar

Kullanıcı markasını bir kez tanıtır; sistem üç yoldan içerik alır, aynı motorla işler ve onayı alınca yayınlar.

| Giriş modu | Ne verilir | Çıktı |
|---|---|---|
| Haberden sıfırdan | Hiçbir şey (Scout kaynakları tarar) | Senaryo + ses/kayıt isteği + video |
| Ham video (edit) | Kameraya konuşulmuş çekim | Kesilmiş, altyazılı, efektli video |
| Bitmiş video (polish) | Kurgulanmış video | Aynı video, markalı ve altyazılı |
| Uzun video (clip) | Ders, yayın, podcast | 3–5 kısa video adayı |

Kullanıcı akışı:

Kurulum: tek komut (docker compose up), macOS / Windows / Linux.
Marka sihirbazı: ad, dil, ton, renk, font, logo, kaynaklar, platformlar, referans videolar, görünüm, hareket kuralları ve imza efektleri → brands/<slug>/ profili.
Üretim: format, kanca, süre, tempo ve diğer seçenekler üç katmanda seçilir (tek tık paket · rehberli sihirbaz · uzman modu); ya da zamanlanmış toplama çalışır.
Onay: edit planı (her efektin nedeniyle, hareket kurallarına göre denetlenmiş) ve önizleme panelde onaylanır.
Yayın: YouTube ve/veya Instagram'a gizli yükleme → son onay → yayın.

Platformlar: YouTube Shorts ve Instagram Reels, platform başına ayrı güvenli alan, metin ve yayın kurallarıyla. Arayüz dili (Türkçe / İngilizce) içerik dilinden ayrı seçilir.

## Kilometre taşları
| Aşama | Kullanıcı ne alır | Ne zaman |
|---|---|---|
| MVP | Kendi ham videosundan kesilmiş, altyazılı, efektli, markalı Short; onaylı | Faz 3 + 4.1 temeli + 8.1 |
| v1 | Tüm seçenek boyutları v1 hedefinde, 3 katmanlı seçim, seçenek kontrol noktası geçildi | Faz 8 sonu (8.5) |
| Pro | Tüm seçenekler Pro hedefinde, yayın ve otomasyon | Faz 12 sonu |
## Seçenek hedefleri

Kullanıcı zengin ve seçilmiş bir katalogdan seçer. Hiçbir seçenek kilitlenmez: akıllı filtre yalnızca varsayılan görünümdür, "tümünü göster" hep vardır, uzman modunda her şey açıktır ve her seçim geri alınabilir. Kesin listeler ilgili görevde araştırılıp onaylanır.

| Boyut | v1 | Pro | Görev | Şu an |
|---|---|---|---|---|
| İçerik formatı | 20 | 25+ | 5.8 | – |
| Kanca tipi | 20 | 30+ | 5.8 | – |
| Görünüm (stil paketi) | 10 | 15+ | 4.3 | 10 ✅ |
| Font çifti (OFL) | 20 | 30+ | 4.6 | 8 font |
| Altyazı stili | 15 | 20+ | 3.3 | 8 |
| Efekt | 40 | 60+ | 3.3–3.5 | 30 |
| Düzen | 10 | 12+ | 3.4 | 10 ✅ |
| Ses efekti (seçilmiş, lisanslı) | ~150, 12 kategori | 300+ | 3.3c-4, 7.3 | 149, 12 kategori ✅ |
| Müzik | 12 hava × 5 parça | 20+ hava | 7.4 | – |
| Dublaj | Ücretsiz yerel yapay ses, dil başına 2–4 ses | + ücretli ses klonlama eklentisi (kapalı, bütçe tavanlı, yalnızca kendi sesin) | 7.6 | – |
| Görsel kaynak | Kendi dosyaların, stok B-roll, Lottie, lisans alanıyla içe aktarma | + yapay zekâ üretim eklentileri (kapalı, bütçe tavanlı) | 7.1–7.5, 7.7 | – |
| Süre | 15 / 30 / 45 / 60 / 90 sn / 3 dk | Platform kurallarına göre | 8.4 | – |
| Tempo | 3 kademe | 5 kademe | 8.4 | – |
| Kapanış çağrısı | 12 tip | 20+ | 9.4 | – |

Kontrol noktasından sonra istek döngüsü hep açık kalır: her istek numaralı bir talep (E-01, E-02, …) olur ve küçük bir PR ile gelir.

## Mimari

Çekirdek tek ve markasızdır; marka profili onu yalnızca ayarlar. Kullanıcı her adımı kontrol panelinden izler ve onaylar.

> [embedded content: Mimari v3 · girişler, çekirdek, panel, platformlar]

Metin işleri (Scout, Scorer, Writer) istenirse GitHub Actions'ta, medya işleri her zaman yerel Docker işçisinde çalışır. Ayrı bir kurgu programı gerekmez; Remotion editörün kendisidir. Ayrıntılı verim ve taşınabilirlik notları arşiv dokümandadır.

## Teknoloji yığını

Ek maliyet sıfır (kullanıcının LLM aboneliği dışında); ücretli sağlayıcılar kapalı eklentidir.

| Katman | Araç | Neden |
|---|---|---|
| Orkestrasyon | Python 3.12 + LangGraph + Pydantic | Döngü, yönlendirme, insan onayı; tipli çıktı |
| LLM | Claude Code (claude -p) · Anthropic / OpenAI API · Ollama | Sağlayıcıdan bağımsız |
| Analiz | faster-whisper, OpenCV 5 (YuNet), U²-Net (onnxruntime), ffmpeg | Kelime zamanları, yüz takibi, kişi ayırma, ses |
| Render | Remotion 4 (resmi skill'ler yerelde kurulur), Three.js; 8 OFL font (Montserrat, Inter, Bebas Neue, Oswald, Playfair Display, Space Grotesk, Poppins, Righteous); emoji Noto Color Emoji (OFL) | Kodla efekt kütüphanesi, 3D |
| Hareket dili | stagorix/render/motion.py + docs/MOTION.md | Efekt görevi, şiddeti, marka kuralları; plan denetimi; efekt başına ses |
| Ses efektleri | Koddan üretilen sesler (MIT) + CC0 paketler (Kenney); katalog ve lisans kaydı render/src/sound/sounds.json | Yeniden dağıtılabilir, her dosya sha256 ile doğrulanır |
| Kontrol paneli | FastAPI + web arayüzü (localhost); bileşenler shadcn/ui + Tailwind (MIT) | İzleme, onay, önizleme, maliyet |
| Varlıklar | Pexels, Pixabay, Mixkit (görsel/video), Freesound (CC0), LottieFiles; içe aktarma; yapay zekâ eklentileri (kapalı) | Dosyalar kullanıcıya iner, lisans kaydı tutulur |
| Dublaj | Piper (yerel, ücretsiz, MIT); ses klonlama eklentisi kapalı | Çok dilli ses |
| Depolama | SQLite + dosya sistemi; Notion opsiyonel | Kurulumsuz çalışır |
| Yayın | YouTube Data API v3, Instagram API | Onaylı yükleme |
| Kurulum | Docker Compose (cpu / gpu), kilitli sürümler, altın test (stagorix verify) | Üç işletim sisteminde aynı çıktı |
| CI | GitHub Actions: Ubuntu/macOS/Windows kontrolleri + Docker altın testi (x86_64 ve arm64) | Her değişiklikte otomatik doğrulama |
| İzleme (opsiyonel) | Langfuse | LLM çağrı kayıtları |
## Yol haritası

Aşama 0 + 12 faz. (S) = Serhat, (C) = Claude. Görev atamak için numarayı yazman yeterli (ör. "3.2 sen yap", "A0.5 sen yap").

Durum (31 Eki): Aşama 0: 4/10 ✅ (geriye dönük, eksikler açık) · Faz 0–2 ✅ (macOS testi 12.0'a ertelendi) · 3.1–3.4 ✅ · 3.5a ✅ (PR #34) · sıradaki: 3.5b (Aşama 0 eksiklerinin sırası Serhat'ın kararında).

### Aşama 0 — Altyapı (talimat v4.2)

Talimata göre ilk özellik kodundan önce kurulur. Büyük kısmı Faz 2'de kuruldu; eksikler geriye dönük kapatılır. Numaralar Faz 0 ile karışmasın diye A0.x.

- [x] A0.1 CI workflow'u, 3 sistemli matrix: Ubuntu / macOS / Windows kontrolleri + Docker altın testi x86_64 ve arm64 (2.6'da) (C)
- [x] A0.2 docs/DECISIONS.md ve docs/ROADMAP.md iskeletleri (2.3'te) (C)
- [x] A0.3 İlk altın test iskeleti: stagorix verify (2.6'da) (C)
- [x] A0.4 .env.example ve proje lisansı (MIT) (2.4'te) (C)
- [ ] A0.5 Pre-commit: secret taraması (C)
- [ ] A0.6 commit-msg hook'u: yapay zekâ imzası ve Co-authored-by engeli; aynı kontrol CI'da da (C)
- [ ] A0.7 ASSETS.md manifesti (dosya · kaynak · lisans · atıf): font, model, ses ve emoji kayıtları tek listede (C)
- [ ] A0.8 CI'da bağımlılık lisans kontrolü (Python + npm) (C)
- [ ] A0.9 DECISIONS.md'ye ADR şablonu (Bağlam · Seçenekler · Karar · Kanıt · Riskler · Durum) (C)
- [ ] A0.10 main branch protection: CI geçmeden merge yok (S)
### Faz 0 — Hazırlık ✅
- [x] 0.1 GitHub reposu (C)
- [x] 0.2 Docker 4.96.3, test geçti (C)
- [x] 0.3 Git, Node, Python, uv (S)
- [x] 0.4 Claude Code + token (S)
- [x] 0.5 Notion bağlantısı + token (C, token S)
- [x] 0.6 Drive shorts-forge/inbox, output (C)
- [x] 0.7 Repo oturuma bağlı (C)
### Faz 1 — Pilot ✅
- [x] 1.1 Sessiz haber pilotu (C)
- [x] 1.2 Ham videodan efektli edit v1 (C)
- [x] 1.3 Değerlendirme: akış iyi, görsel zenginlik ve ses kalitesi gelişmeli (S)
### Faz 2 — Toparlama ve repo iskeleti ✅
- [x] 2.1 Repoyu stagorix olarak yeniden adlandırmak (C)
- [x] 2.2 Ayrı "Stagorix" Claude projesi + ilkeler talimatlara (S)
- [x] 2.3 CLAUDE.md, README, docs/ARCHITECTURE, DECISIONS, ROADMAP (C)
- [x] 2.4 Klasör yapısı, pyproject.toml, package.json, CLI iskeleti (C)
- [x] 2.5 Docker cpu / gpu profilleri, kilitli sürümler, fontlar ve modeller imajda (C)
- [x] 2.6 Altın test (stagorix verify) + CI (C)
- [x] 2.7 Remotion resmi skill'leri: belgelenmiş yerel kurulum, repoya kopyalanmaz (C)
- [ ] 2.8 Kurulum testi (S) — Windows ✅, Linux ✅ (CI); macOS açık, 12.1'den önce zorunlu
### Faz 3 — Çekirdek motor
- [x] 3.1 Analiz: Whisper, yüz takibi (sanal kamera), kişi ayırma, ses temizliği (C) — gerçek videolarla doğrulandı
- [x] 3.2 Flub dedektörü (C)
  - [x] 3.2a Tespit + güven puanlı liste (stagorix flubs) — hatalı videoda bilinen 5 takılmanın 5'i, temiz videoda 0 otomatik işaret
  - [x] 3.2b Terminalde onay (flubs --review) + önizleme (stagorix cut) — gerçek videoda 3 kesim, 26,1 sn → 24,9 sn, geçişler doğal
- [x] 3.3 Efekt kütüphanesi (C) — hedef v1: 40 efekt, 15 altyazı stili
  - [x] 3.3a Konuşan kafa efektleri tema skalasıyla: altyazı (5 stil), konuşmacının arkasında başlık, kamera yakınlaştırma/whip, etiket, kapanış, renk düzeltme; paketli fontlar; güvenli alanda hazır konumlar; vitrin + stagorix showcase
  - [x] 3.3b Hareket dili: efekt görevleri (kanca, vurgu, geçiş, bilgi, kapanış), şiddet ve marka kuralları; stagorix effects, stagorix check-plan, docs/MOTION.md
  - [x] 3.3c Paket A
  - [x] 3.3c-1 Altyazı stilleri bold, reveal, marker (toplam 8); emoji pop; sayı pop; kamera sarsıntısı
  - [x] 3.3c-2 Geçişler: glitch, iris (maske), zoom blur; vitrin kendi videonla (--footage)
  - [x] 3.3c-3 10 hazır görünüm (stagorix looks, showcase --look, görünüm videosu); 5 yeni OFL font
  - [x] 3.3c-4 Ses kütüphanesi: 12 kategoride 149 ses (49 koddan üretilmiş, 100 Kenney CC0), lisans kaydı, efekt başına varsayılan ses, vuruş başına tek ses, stagorix sounds list/build/reel
  - [x] 3.3d Paket B
  - [x] 3.3d-1 Veri kartları: sütun grafik, çizgi grafik, A vs B, sayı satırı
  - [x] 3.3d-2 Konuşmacı efektleri: arka plan bulanıklaştırma, arka plan değiştirme, parlak çerçeve, renk vurgusu; kişi maskesi iki kalitede (stagorix matte: taslak MediaPipe ~4 ms/kare, final U²-Net ~380 ms/kare), yalnızca efekt saniyeleri için
  - [x] 3.3e Pilot kartları: alıntı balonları, kontrol listesi, manşet duvarı, zaman çizelgesi, rozet, spot ışığı
- [x] 3.4 Düzenler: hedef v1 10 (C)
  - [x] 3.4a Tam yüz, bölünmüş ekran, yüz üstünde kart, telefon içinde, resim içinde resim (stagorix layouts, düzen videosu)
  - [x] 3.4b B-roll + köşede yüz, arka plan değiştirme, tepki (kaynak satırı zorunlu), ekran kaydı + yüz, sadece metin
- [ ] 3.5 Yeni efektler: liste kartları, ilerleme çubuğu, telefon mock-up, orbit, pull-back, zoom-through, vertigo, arayüz/diyagram sahneleri, logo yığını (logolar kullanıcıdan), kelimeye senkron kinetik tipografi (C)
  - [x] 3.5a Kamera hareketleri: orbit, pull-back, zoom-through, vertigo (arka plan ve konuşmacı ayrı derinlik katmanı)
  - [ ] 3.5b İlerleme çubuğu, arayüz/diyagram sahnesi, logo yığını, kelimeye senkron kinetik tipografi
- [ ] 3.6 Taslak render önizleme için (540p, düşük fps, CPU'da ~4× hızlı); final render yalnızca onaydan sonra, −14 LUFS; Remotion'ı değiştirilebilir yapan ince render arayüzü (C)
### Faz 4 — Marka sistemi
- [ ] 4.1 Marka profili şeması (brand.yaml, sources.yaml, tokens.json, motion-system.md) ve seçenek kataloğu + marka varsayılanları (C) — dile özgü dolgu sesleri Whisper'a ipucu; hareket kuralları profilde; kural geçmişi (her değişiklik kaynağıyla: stil kartı, varyant seçimi, geri bildirim, izlenme verisi; geri alınabilir); öğrenme modu: otomatik öner / her seferinde sor / kapalı
- [ ] 4.2 Marka kurulum sihirbazı, 4.4'ten sonra (C) — ilk adımda üç yol: beğendiğin videolardan öğren · hazır görünüm seç · uzman modu; her adım atlanabilir
- [ ] 4.3 Görünümler (stil paketleri): 10 görünüm 3.3c-3'te hazırlandı; referanslardan stil kataloğuyla 15+'ya (C), onay (S)
- [ ] 4.4 Referans videodan stil kartı (extract-style), 4.2'nin önüne alındı (C), ilk referanslar (S) — kesim temposu, konuşma hızı, zoom sıklığı, altyazı konumu/harf/kelime sayısı, renk, en yakın font; her değer güven puanıyla onaya sunulur. Videolar yerelde kalır, profile yalnızca parametreler girer; yt-dlp ile indirme opsiyonel ve kullanıcının sorumluluğunda
- [ ] 4.5 İlk profil: Random Talks Academy (S marka bilgisini verir, C kurar)
- [ ] 4.6 Font çiftleri: 20 OFL çift, Latin Extended destekli (C), seçim (S)
### Faz 5 — Ajanlar (LangGraph)
- [ ] 5.1 LLM adaptörleri (C)
- [ ] 5.2 Scout + tekrar ayıklama (C), kaynak listesi (S)
- [ ] 5.3 Scorer (C), 20 örnekte puan onayı (S)
- [ ] 5.4 Writer + doğrula/yeniden yaz döngüsü (C), ton onayı (S)
- [ ] 5.5 Editor ajanı (edit planı; hareket dili kurallarına uyar, check-plan ile denetlenir) (C) — serbest metin geri bildirim ("zoom fazla") profil değişikliği önerisine dönüşür, onayla uygulanır
- [ ] 5.6 Görsel kontrol ajanı (qa-frames), puanlama ölçütüyle (C)
- [ ] 5.7 Proje skill'leri: edit-raw-video, news-short, extract-style, qa-frames (C)
- [ ] 5.8 Format ve kanca kütüphanesi: 20 kanıtlanmış kısa video formatı, 20 kanca tipi, kaynaklarıyla (C), onay (S)
### Faz 6 — Kontrol paneli
- [ ] 6.1 Çalıştırma ve olay kaydı (her adım, süre, token, maliyet) (C)
- [ ] 6.2 Panel: iş listesi, canlı ajan akışı, durdur / yeniden dene (C) — profesyonel UI/UX: shadcn/ui, önce tıklanabilir prototip
- [ ] 6.3 Onay ekranı: edit planı, önizleme, yayın onayı; varyant seçimi (2–3 taslak açılış, farklı kanca/görünüm/tempo; seçim profile işlenir; kapatılabilir) (C)
- [ ] 6.4 Marka sihirbazı ve ayarlar panelde; 3 katmanlı seçim (tek tık paket, rehberli sihirbaz, uzman modu), uyum filtresi + "tümünü göster", arama ve favoriler (C)
- [ ] 6.5 Notion opsiyonel eşitleme + mobil bildirim (C)
- [ ] 6.6 Langfuse opsiyonel bağlantı (C)
- [ ] 6.7 Arayüz Türkçe ve İngilizce (dil başına bir çeviri dosyası), içerik dilinden ayrı seçilir (C)
### Faz 7 — Varlık katmanı
- [ ] 7.1 Kendi dosyaların (assets/) + öncelik kuralı (C)
- [ ] 7.2 Pexels, Pixabay, Mixkit, Lottie istemcileri + lisans kaydı (C)
- [ ] 7.3 Ses kütüphanesini 300+'a çıkarmak (diğer Kenney CC0 paketleri: impact, digital, sci-fi; elle seçilmiş Freesound CC0) + stagorix sounds reel ile seçim (C), seçim (S)
- [ ] 7.4 Müzik: 12 hava × 5 parça; kesim ve efektler ritme oturur (C), seçim (S)
- [ ] 7.5 Generator arayüzü + yapay zekâ üretim eklentileri (Higgsfield vb.), kapalı, bütçe tavanlı (C)
- [ ] 7.6 Dublaj: yerel ücretsiz yapay ses (Piper); ücretli ses klonlama eklentisi kapalı, yalnızca kendi ses (C)
- [ ] 7.7 Her türlü dosyayı içe aktarma (görsel, video, ses, ses kaydı), lisans alanı zorunlu (C)
### Faz 8 — Kendi videonu yükle
- [ ] 8.1 edit ve polish modları (C) — MVP; stagorix feedback: yapılandırılmış geri bildirim (tempo, zoom, efekt yoğunluğu, altyazı boyutu) bu video ya da her zaman için profile işlenir
- [ ] 8.2 clip modu (C)
- [ ] 8.3 Kendi videolarınla test (S)
- [ ] 8.4 Süre ve tempo hazır ayarları (C)
- [ ] 8.5 Seçenek kontrol noktası: tüm seçenekler gerçek videolarla denenir, her biri tut / düzelt / çıkar (S) — v1
### Faz 9 — Yayın
- [ ] 9.1 Platform katmanı: YouTube ve Instagram profilleri (C)
- [ ] 9.2 YouTube: Google Cloud projesi + OAuth (S), onaylı yükleme (C)
- [ ] 9.3 Instagram: uygulama izni (S), geçici barındırma + onaylı yayın (C)
- [ ] 9.4 Kapanış çağrıları: 12 tip (C)
### Faz 10 — Otomasyon
- [ ] 10.1 Zamanlayıcı (yerel cron + GitHub Actions) (C)
- [ ] 10.2 Secret'lar (S)
- [ ] 10.3 Uçtan uca test (S + C)
### Faz 11 — İlk gerçek hafta (Random Talks Academy)
- [ ] 11.1 3 video üretip yayınlamak (S + C)
- [ ] 11.2 Hataları düzeltmek (C)
- [ ] 11.3 Metrikler ve token/süre ölçümü (S + C)
- [ ] 11.4 İzlenme verisi: izleyicinin ayrıldığı anlar efekt ve tempoyla eşleştirilir, marka kuralı değişikliği önerilir (onaylı) (C)
### Faz 12 — Açık kaynak ve CV
- [ ] 12.0 Kapı: 2.8'deki macOS kurulum testi geçer (S); render gözden geçirme: Remotion şirket lisansı ve Hyperframes (Apache-2.0) olgunluğu, eklensin mi/geçilsin mi (C)
- [ ] 12.1 README, ekran görüntüleri, demo GIF (C, GIF S)
- [ ] 12.2 Puanlama değerlendirme raporu (C)
- [ ] 12.3 DaVinci'ye dışa aktarım, opsiyonel (C)
- [ ] 12.4 CV ve LinkedIn metni (C)
## Kararlar günlüğü (özet)

Tam ve güncel liste: repo docs/DECISIONS.md.

| Tarih | Karar | Gerekçe |
|---|---|---|
| 31 Eki | Proje talimatları v4.2; plan dokümanı da v4.2'ye atladı. Yol haritasına geriye dönük "Aşama 0: Altyapı" eklendi (A0.1–A0.10); plan eşitleme kilometre taşlarında ve proje sohbetlerinde | Talimat ve plan birlikte sürüm atlar; altyapı eksikleri görünür olsun |
| 30 Eki | Kamera hareketleri (orbit, pull-back, zoom-through, vertigo) 2D derinlik efekti: arka plan ve konuşmacı ayrı katman; kendi videonda konuşmacı katmanı kişi maskesinden. Telefon mock-up ve liste kartları 3.5'ten çıkarıldı (düzen ve kontrol listesi karşılıyor) | Konuşan kafa videosunda 3D sahne yok; iki katmanlı paralaks yeterli derinliği verir; gerçek 3D Pro'da |
| 30 Eki | 5 düzen daha (toplam 10): B-roll + yuvarlak köşe yüz, arka plan değiştirme, tepki (kaynak satırı zorunlu), ekran kaydı + üst köşede yüz, sadece metin. Altın test tam kapsamla kalır (Serhat'ın kararı); Docker yalnızca gerektiğinde açık | Tepki videosu başkasına ait, kaynak gösterilmeli; test gücü hızdan önce |
| 30 Eki | Düzenler tek JSON'da (render + CLI); konuşmacı her kutuda yüze göre kırpılır; her düzenin önerilen altyazı konumu var; yüz üstünde kartta konuşmacı aşağı kayar, yüz görünür kalır; resim içinde resim sol/üst köşede, platform butonlarından uzak | Yüz her düzende kadrajda; altyazı dikiş ve karta çarpmaz |
| 30 Eki | Pilot kartları temaya taşındı: alıntı balonları, kontrol listesi, manşet duvarı (kanca), dikey zaman çizelgesi, rozet, spot ışığı; büyük harf her zaman markanın diline göre | Markadan ve dilden bağımsız (Türkçe i/İ); dikey çizelge telefonda yukarıdan aşağı okunur |
| 30 Eki | Remotion kalır; 3.6'da ince render arayüzü, 12.0'da Hyperframes yeniden değerlendirilir; 3'ten fazla çalışanlı şirketler için Remotion lisansı README'de | Tam taşıma ~25–40 sa; arayüz geçişi ucuz tutar |
| 30 Eki | Dış projelerden yalnızca fikir alınır, lisansıyla docs/REFERENCES.md'ye yazılır (mg-styles-15 MIT, lemo-opuscar CC BY, pdoom-video MIT); lisanssız repolar yalnızca izlenir | Kod kopyalanmaz; atıf ve lisans net kalır |
| 30 Eki | Logo yığını efekti (3.5); logolar her zaman kullanıcıdan | Logolar başkasının ticari markası |
| 30 Eki | Konuşmacı efektleri için kişi maskesi iki kalitede: taslak MediaPipe selfie (ONNX, sabit sürüm + SHA-256), final U²-Net; yalnızca efekt saniyeleri (Serhat'ın seçimi: C). Maskeler küçük gri PNG, CSS maske olarak uygulanır | Ölçüm: taslak ~4 ms/kare, U²-Net ~380 ms/kare; mediapipe paketi OpenCV ile çakıştığı için reddedildi |
| 30 Eki | Veri kartları: yatay sütun grafik, kendini çizen çizgi grafik, A vs B, sayı satırı; ortak kart çerçevesi, sayılar markanın diline göre | Yatay çubukta etiketler telefonda okunur; bilgi kartları ritim değil içerik taşır |
| 30 Eki | Profil dört kaynaktan öğrenir: referans stil kartı (4.4, sihirbazdan önce), varyant seçimi (6.3), geri bildirim (8.1 yapılandırılmış, 5.5 serbest metin), izlenme verisi (11.4); hepsi parametre olarak, kural geçmişi ve geri alma ile; öğrenme modu öner / sor / kapalı | İnsan ne istediğini tarif edemez ama görünce tanır; parametreler her sistemde aynı sonucu verir ve denetlenir. Instagram'daki skill yöntemiyle kıyaslanarak seçildi |
| 30 Eki | Öğrenilen her değer varsayılandır, kilit değildir: sihirbazda referans / hazır görünüm / uzman modu; varyant ve öğrenme kapatılabilir | Hiçbir şey kilitlenmez |
| 30 Eki | Taslak render (540p) önizleme ve varyantlar için; tam render onaydan sonra | CPU render en yavaş adım; taslak varyantları ucuzlatır |
| 30 Eki | Ses kütüphanesi yalnızca iki kaynaktan: koddan üretilen sesler (MIT) ve CC0 paketler; Mixkit, Pixabay, Sonniss ses için kullanılmaz (Serhat'ın seçimi: C) | Stagorix kütüphaneyi dağıtıyor; bu lisanslar sesleri kütüphane olarak yeniden dağıtmayı yasaklıyor |
| 30 Eki | Ses kataloğu ve lisans kaydı sounds.json'da; indirilen her dosya sabit bağlantı + sha256; dosyalar repoya girmez, Docker imajında üretilir | Her varlığın kaynağı kayıtlı; değişen dosya sessizce girmez |
| 30 Eki | İlk CC0 paket Kenney Interface Sounds (100 ses), commit'e sabitlenmiş GitHub kopyasından; diğer Kenney paketleri 7.3'te | kenney.nl indirme bağlantıları her güncellemede değişiyor |
| 30 Eki | Her efektin varsayılan sesi ve vuruş noktası var; aynı vuruşta yalnızca en güçlü efekt ses çıkarır; sesler ses yüksekliğine göre eşitlenir, sese 8–12 dB altında durur; görünüm başına ses seviyesi | Ses kurgucularının kuralı: efekt sesi konuşmanın altında, üst üste binmez, kesmeyle aynı anda |
| 30 Eki | Darbe ve düşüş seslerine harmonik eklendi | Shorts çoğunlukla telefon hoparlöründen dinleniyor (150 Hz altı neredeyse çalmıyor); ölçüm: duyulan pay %0–46 → %31–73 |
| 30 Eki | 10 hazır görünüm tek JSON'da (render + CLI ortak); 5 yeni OFL font | Sihirbaz, ajanlar ve render aynı kaynağı kullanır; v1 hedefi erken tamamlandı |
| 30 Eki | Arayüz dili Türkçe ve İngilizce (6.7), içerik dilinden ayrı | Kullanıcı arayüz dilini videolarının dilinden bağımsız seçer |
| 30 Eki | Geçişler glitch (güçlü), iris (orta, marka renginde), zoom blur (orta) | Kısa videoda whip dışında en çok kullanılan bölüm geçişleri |
| 30 Eki | Kilometre taşları: MVP → v1 (faz 8 sonu) → Pro (faz 12 sonu) | Vaat edilen MVP yakın kalır; zenginlik iki ölçülebilir adımda büyür |
| 30 Eki | 14 seçenek boyutu için v1 ve Pro hedefleri (format, kanca, görünüm, font, altyazı, efekt, düzen, ses, müzik, dublaj, kaynak, süre, tempo, kapanış) | Kullanıcıya yalnızca efekt değil profesyonel ve geniş bir seçim yelpazesi; dayanak: kısa video format ve kanca araştırmaları |
| 30 Eki | Seçim 3 katmanda (tek tık, rehberli, uzman); uyum filtresi; hiçbir şey kilitlenmez, "tümünü göster" hep var, her seçim geri alınabilir | Zenginlik ile seçim yorgunluğu (Hick yasası) dengesi, kullanıcıyı kısıtlamadan |
| 30 Eki | Kontrol noktasından (8.5) sonra istek döngüsü hep açık (E-xx) | Kütüphane ihtiyaç ve trendlerle büyür |
| 30 Eki | Kullanıcı kendi görsel, video, ses ve ses kayıtlarını her zaman içe aktarır; ücretli ses klonlama ve yapay zekâ üretimi kapalı eklenti, bütçe tavanlı | Varsayılan ücretsiz; veri ve seçim kullanıcıda |
| 30 Eki | Emoji: Noto Color Emoji (OFL, imajda) | Her sistemde aynı ve detaylı; Twemoji'nin her videoda atıf zorunluluğu yok; Apple emojileri kullanılamaz |
| 30 Eki | Yeni altyazı stilleri bold, reveal, marker; emoji pop (hafif), sayı pop (orta, dile göre biçim), sarsıntı (orta) | Kısa videoda en yaygın vurgu biçimleri |
| 30 Eki | Hareket dili: her efektin görevi ve şiddeti var; marka kuralları (kanca ilk 1 sn, vuruşlar arası ≥ 2,5 sn, tekrar ≥ 6 sn, dakikada en fazla 4 güçlü efekt, kapanış, imza efektleri); 0,3 sn içindeki efektler tek vuruş | Dayanak: IBM Carbon, Material hareket katmanları; Shorts izlenme rehberleri. Sayılar başlangıç değeri |
| 30 Eki | Efekt kataloğu Python'da tek yerde; kataloğa girmeyen efekt testi kırar | Editor ajanı ve denetçi aynı kaynağı kullanır |
| 30 Eki | Her adımda gereken uzmanlık belirlenir; kararlar kaynak, veri ve ölçüme dayanır | Profesyonel kalite ve izlenebilir gerekçe |
| 29 Eki | Efekt yol haritası "pro yol": hareket dili → paket A + görünümler + ses → paket B | Sebebi olan, tutarlı efektler; ses görüntü kadar önemli |
| 29 Eki | Efektler sabit skalalı temadan okur; 4.1'e kadar nötr tema | Marka ve sihirbaz değer seçer |
| 29 Eki | Paketli fontlar: Montserrat, Inter, Bebas Neue (OFL); render fontlar yüklenene kadar bekler | Her sistemde aynı harfler |
| 29 Eki | Yazı konumu adla seçilir, platform güvenli alanı içinde | Yazı platform butonlarının altına girmez |
| 29 Eki | Vitrin inceleme aracı, altın testin parçası ve ileride şablon seçici; stagorix showcase | Görsel bozulmayı CI yakalar |
| 29 Eki | Whisper'ın yazmadığı dolgu sesleri için dile özgü ipucu marka profilinde (4.1) | Dolgu sesleri dile özgü |
| 29 Eki | Takılma onayı terminalde; stagorix cut ayrı önizleme yazar, kaynak değişmez, 10 ms ses geçişi | Geri alınabilir, çıt yapmaz |
| 29 Eki | Takılma dedektörü kelime zamanlarıyla, harf başına saniye; güven puanı ≥ %60 önceden işaretli | Dilden bağımsız; karar kullanıcının |
| 29 Eki | Duraksamalar kısaltılır, silinmez (0,6 / 0,3 / 0,2 sn); uzatma eşiği 2,5×; tekrar yalnızca yarım kalmışsa kesilir | Doğal konuşma; iki gerçek kayıtla ayarlandı |
| 29 Eki | Sanal kamera: ölü bölge + alt-piksel kırpma | 51 sn'de 203 hareket → 0 |
| 29 Eki | Kişi ayırma: U²-Net onnxruntime ile, SHA-256 sabit, yalnızca açılışta | Daha az bağımlılık, hız |
| 29 Eki | Ses: 80 Hz filtre, kompresör, −16 LUFS; final −14 LUFS | Temiz ses |
| 29 Eki | Whisper small imajda; dil çağırandan gelir ya da algılanır | Çevrimdışı; dilden bağımsız |
| 29 Eki | Altın test: SSIM ≥ 0,99 + format + transkript + kamera + kesim + ses; arm64'te de | Apple Silicon'u CI'da dolaylı kapsar |
| 29 Eki | macOS kurulum testi 12.0 kapısına ertelendi | Şu an Mac yok |
| 29 Eki | Remotion skill'leri repoya kopyalanmaz | Lisanssız dosya repoya girmez |
| 29 Eki | PR'ları Serhat açar; Claude dal açar, push eder | Araç PR'lara silinemeyen imza ekliyordu |
| 28 Eki | Hiçbir yerde yapay zekâ aracı imzası yok | Sahiplik Serhat'ta |
| 28 Eki | İsim Stagorix; üç değişmez ilke | Platformdan bağımsız isim; marka, sistem, kontrol |
| 28 Eki | Kendi kontrol paneli; Notion opsiyonel; Instagram Reels kapsamda | İlke 3; aynı motor + platform katmanı |
| 28 Eki | Yüz/ses karışık; ücretli sağlayıcılar kapalı; Claude Motion gelirse Remotion'ın yanına; Yanny Studio alınmıyor | Kullanıcı tercihi; otomasyon ve taşınabilirlik |
| 27 Eki | Mimari v2: bulut (metin) + yerel Docker (medya); ayrı editör yok; 3D için Three.js; YouTube yüklemesi yalnızca onayla | Pilot bulguları; ilke 3 |
| 25 Eki | Drive için stai hesabı | Alan doluyordu |
| 24 Eki | LangGraph orkestratör, Remotion render | CV değeri + MabrAIn'e taşınabilirlik |
## Açık konular ve bağlantılar
- [ ] Marka tescili: TÜRKPATENT, EUIPO, USPTO'da "Stagorix", sınıf 9 ve 42 (S)
- [ ] Alan adı ve sosyal medya kullanıcı adları (S)
- [ ] Drive klasörü "Çevrimdışı kullanılabilir" ve not_api dosyasının silinmesi (S)
- [ ] Random Talks Academy marka bilgisi (S)
- [ ] macOS kurulum testi, 12.1'den önce (S)
- [ ] Farklı konuşmacıyla 1–2 rastgele video testi (takılma eşikleri) (S)
- [ ] Vitrin için gerçek bir kişinin videosunu seçmek (S)
- [ ] Ses kütüphanesini kulakla dinleyip tut / çıkar kararı (stagorix sounds reel) (S)

Bilinen notlar: 9:16 render CPU'da yavaş (36 sn vitrin ~5 dk; 3.6) · İngilizce terimler yanlış tanınıyor (4.1) · kişi ayırma parmak uçlarını kaçırıyor · takılma eşikleri yeni konuşmacılarla yeniden ölçülmeli · kelimeye gömülü "ııı" yakalanmıyor (4.1) · hareket kuralı sayıları gerçek izlenme verisiyle ayarlanacak · seçenek hedefleri kapsamı ~30–40 saat ek iş getiriyor · ses seçimleri ölçümle yapıldı (Claude sesleri duyamıyor); son karar kulakla verilecek · ses ile konuşma dengesi gerçek kurguda (3.6, 8.1) ayarlanacak · Kenney seslerinin bir kısmı oyun havasında · arka plan bulanıklaştırmada saç çevresinde hafif hale var (taslak maskede belirgin, final maskede az) · final maske uzun videoda baştan çözerek ilerliyor; ileride atlama (seek) eklenecek.

Bağlantılar:

Repo: github.com/serhattay1907/stagorix
İlerleme: docs/ROADMAP.md · Kararlar: docs/DECISIONS.md · Hareket dili ve ses: docs/MOTION.md · Referanslar: docs/REFERENCES.md
Arşiv (v1–v2.1, tüm ayrıntılar): Ana Plan — Arşiv
Tasarımlar (kapak, marka/hareket sistemi, 4 şablon): Tasarım tuvali