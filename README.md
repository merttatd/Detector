# Detector 5.0

Türkçe ve İngilizce metinlerde AI yazımına benzeyen, insan yazımına benzeyen ve belirsiz kalan bölümleri renklendirir. PDF, DOCX, TXT ve yapıştırılan metinleri destekler. Analiz bilgisayarınızda çalışır.

## Kullanım

- **Windows x64** — Releases bölümünden `Detector-5.0-Windows-x64.zip` dosyasını indirin. ZIP’in tamamını çıkarın ve `Detector.exe` dosyasını açın. `app` klasörünü aynı dizinde tutun.
- **Tarayıcı** — `index.html` dosyasını indirip güncel bir tarayıcıda açın. Kurulum gerektirmeyen bu sürüm hızlı analiz yapar.

En az 80 kelime girin. İngilizce araştırma özetlerinde **Akademik · EN** seçeneğini deneyin. Dosya sınırı 25 MB. Taranmış PDF’lerde OCR ile okunan metni kontrol edin.

## Kaynak koddan çalıştırma

Python 3.12 ile proje dizininde bir sanal ortam oluşturup etkinleştirin. İlk kurulumda yaklaşık 850 MB model indirilir.

```sh
python -m pip install -r requirements.txt
python download.py
python main.py
```

Derin analiz CPU kullanır. Kurulumdan sonra internet gerekmez. Windows paketini yeniden üretmek için Windows x64 ve Python 3.12 ile `python build_windows.py` çalıştırın.

**Sonuçlar yazarlık kanıtı değildir.** Yüzdeler incelenen kelimelerin sınıflara dağılımını gösterir. [Yöntem, testler ve sınırlamalar](NOTES.md)
