# Detector 5.0

Türkçe ve İngilizce metinlerde AI yazımına benzeyen, insan yazımına benzeyen ve belirsiz kalan bölümleri renklendirir. DOCX, TXT ve yapıştırılan metinleri destekler. Analiz yereldir ve GPU gerektirmez.

**Hızlı kullanım** — `index.html` dosyasını açın ve en az 80 kelimelik düz yazı girin. İngilizce araştırma özetleri için **Akademik · EN** seçeneğini deneyin.

**Derin analiz** — Python 3.12 ile proje dizininde aşağıdaki komutları çalıştırın. İlk kurulum için internet ve yaklaşık 850 MB model indirmesi gerekir.

```sh
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python download.py
python main.py
```

Tarayıcıda **Derin** modunu seçin. Analiz CPU üzerinde çalışır. Belgeler harici sunucuya gönderilmez.

Yüzdeler yazarlık olasılığını değil, incelenen kelimelerin sınıflara dağılımını gösterir. Tek başına akademik karar için kullanmayın.

[Yöntem, testler ve sınırlamalar](NOTES.md)
