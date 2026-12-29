# Detector 4.0

Türkçe ve İngilizce metinlerde AI yazımına benzeyen, insan yazımına benzeyen ve belirsiz kalan bölümleri renklendiren yerel analiz aracı. DOCX, TXT, yapıştırma ve PDF olarak yazdırma desteği sunar.

**Hızlı analiz** için `index.html` dosyasını güncel bir tarayıcıda açın. En az 80 kelimelik düz yazı kullanın.

**Derin analiz** İngilizce içindir. Python 3.12 ile aşağıdaki komutları çalıştırın. İlk kurulumda internet gerekir. Model dosyaları yaklaşık 510 MB tutar.

```sh
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux için bunun yerine: source .venv/bin/activate
python -m pip install -r requirements.txt
python download.py
python main.py
```

Tarayıcıda **Derin** seçeneğini seçin. Türkçe metinler hızlı modda işlenir. Analiz cihazda çalışır. Belgeler harici sunucuya gönderilmez.

**Sınırlar** — Yüzdeler incelenen kelimelerin sınıflara dağılımıdır. %0 AI kullanılmadığını kanıtlamaz. Aynı belgenin bölümleri farklı sonuç verebilir. Tek başına akademik karar için kullanmayın.

[Yöntem, testler ve kaynaklar](NOTES.md)
