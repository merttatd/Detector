# Detector 5.0 • Yöntem ve testler

## Modeller

- Hızlı İngilizce modelinde 4.0'ın karakter ve üslup modellerine sözcük ve sözcük çifti örüntüleri eklendi. Yeni sınıflandırıcı 50 kelimelik, 25 kelime aralıklı 581.975 örtüşen pencereyle eğitildi. 251.782 akademik pencereye eğitimde daha fazla ağırlık verildi. Bunlar bağımsız belge sayıları değildir.
- Akademik İngilizce profili, 440 makalenin özgün ve üretilmiş özetleriyle eğitilmiş iki ek sınıflandırıcı kullanır. Genel ve akademik puanlardan büyük olanı, diğerinin %12'si ve −0,65 ofsetiyle birleştirir. Özetlere özgü örüntüler genel metinlerde yanıltıcı olabilir.
- Türkçe hızlı mod sözcük ve karakter modellerini birleştirir. Derin modda çok dilli mmBERT puanına %10 ağırlık verilir. İngilizce derin mod yerel sınıflandırıcıları, ModernBERT ve mmBERT puanlarını sırasıyla %35, %30 ve %35 ağırlıkla birleştirir. Ham puanlar ölçeklenip sınırlandırılır. ±0,85 aralığı belirsizdir. DistilGPT2 ve MiniLM, İngilizce ayrıntıları için çalışır. Bu ölçümler yüzdeleri değiştirmez.
- Derin model çıkarımı yalnızca ONNX Runtime CPUExecutionProvider kullanır. Araç belgeyi diske kaydetmez. Yerel sunucu sadece 127.0.0.1 üzerinden çalışır ve etkinlik kesilince yaklaşık dört dakika sonra kapanır.

## Yorumlama

Tam uyum, tüm sınıflandırıcıların puan işaretlerinin örtüştüğü blokların kelime payıdır. Ağırlıklı karar ile tam uyum farklı ölçülerdir. Bir bölüm AI sınıfına girebilir ve modeller yine de anlaşamayabilir.

Güven düzeyinde hızlı modelin mutlak puanına göre üç doğrulama grubu kullanılır. Grup doğruluğunun Wilson alt sınırı, model uyumu, metin uzunluğu ve düzenleme sinyali birlikte değerlendirilir. Bu deneysel gösterge, kalibre edilmiş belge olasılığı değildir. Farklı bir veri kaynağında güven düzeyi yanıltıcı olabilir.

İngilizce düzenleme sinyali, 3.000 MixSet revizyonu, özgün karşılıkları ve ek kontrol metinleriyle eğitildi. Eşik 0,65 olarak seçildi. 600 revizyonun 114'ü ve 1.522 kontrol parçasının 72'si işaretlendi. Duyarlılığı sınırlıdır. Sonuç AI yüzdesine eklenmez. Mor çizgi, komşu bloklarda sözcük uzunluğu, çeşitlilik, kısa ve uzun kelime oranı ile noktalamanın belirgin değiştiği yerleri gösterir. Yazar değiştiği sonucuna varılamaz.

## Yerel testler

Hızlı modda her parçanın yarısından fazlası bir sınıfa girerse o sınıf seçildi. Kalanlar kararsız sayıldı. İngilizce COAI özetleri makale kimliğine göre ayrıldı. Eğitimde 440 çift, değerlendirmede 155 çift vardı. İlk 160 kelime kullanıldı. Genel karşılaştırmada rasbt test kümesinden ilk 130 kelimelik parçalar kullanıldı.

| Veri ve profil | İnsan doğru / AI sanılan / kararsız | AI doğru / insan sanılan / kararsız |
|---|---:|---:|
| COAI genel | 152 / 2 / 1 | 20 / 112 / 23 |
| COAI akademik | 148 / 0 / 7 | 118 / 13 / 24 |
| rasbt genel | 724 / 6 / 22 | 739 / 10 / 21 |
| rasbt akademik | 731 / 5 / 16 | 699 / 22 / 49 |

Genel profilde 1.522 parçada insanı AI sanma oranı %0,80, AI'ı insan sanma oranı %1,30 ve AI sınıfı F1 skoru %97,56 oldu. F1 hesabında kararsız kalan AI örnekleri kaçırılmış sayıldı. Derin modun her veri türünde daha iyi sonuç verdiği gösterilmedi.

Dört adet 125 kelimelik parça birleştirilerek her seviyede 25 deneme yapıldı. Aynı parçalar farklı oranlarda tekrar kullanıldı.

| Hedef AI payı | 4.0 hızlı ortalama | 5.0 hızlı genel ortalama |
|---|---:|---:|
| %0 | %1,5 | %0,5 |
| %25 | %28,2 | %24,9 |
| %50 | %54,9 | %52,5 |
| %75 | %78,8 | %76,5 |
| %100 | %97,9 | %97,5 |

Bunlar geliştirme sırasında gözlenen testlerdir. Değerlendirme örnekleri model ağırlıklarını öğrenmek için kullanılmasa da sonuçlara bakılarak profil ve eşikler seçildi. Kör veya bağımsız denetim yapılmadı. Karışım deneyleri, cümleleri insan eliyle yeniden yazılmış belgeleri temsil etmez. Çeviri, ikinci dilde yazım ve düzenlemeler yanlış sonuç verebilir.

## Kaynaklar

- [Human vs AI 50K](https://huggingface.co/datasets/rasbt/human-vs-ai-50k), [HC3](https://huggingface.co/datasets/Hello-SimpleAI/HC3), [Arabic-English-Turkish AI Human Text](https://huggingface.co/datasets/aycabostancioglu/Arabic-English-Turkish-AI-Human-Text)
- [COAI](https://huggingface.co/datasets/coai/ai-text-detection-benchmark), [MixSet](https://huggingface.co/datasets/ONE-Lab/MixSet), [TOEFL](https://github.com/Weixin-Liang/ChatGPT-Detector-Bias), [TextSight](https://huggingface.co/datasets/textsightai/ai-text-detection-benchmark-2026)
- [Çok dilli mmBERT dedektörü](https://huggingface.co/sloptotal/multilingual-fast-ai-detector)
- [MLSUM](https://huggingface.co/datasets/reciTAL/mlsum), [Turkish Wikipedia](https://huggingface.co/datasets/Mursel/Turkish-wikipedia-10k), [Self Instruct](https://huggingface.co/datasets/CausalLM/GPT-4-Self-Instruct-Turkish), [Turkish Chat](https://huggingface.co/datasets/Quardo/Turkish-Chat_GPT-4O), [Turkish Alpaca](https://huggingface.co/datasets/Quardo/Turkish-Alpaca-GPT-4O-V2)
- [ModernBERT](https://huggingface.co/onnx-community/answerdotai-ModernBERT-base-ai-detector-ONNX), [MiniLM](https://huggingface.co/Xenova/all-MiniLM-L6-v2), [DistilGPT2](https://huggingface.co/Xenova/distilgpt2)
- DOCX okuma için fflate 0.8.2 kullanılır. MIT lisans metni HTML dosyasındadır. Üçüncü taraf kaynaklarının lisans koşulları kendi sayfalarında yer alır. Harici model dosyaları ve eğitim metinleri depoya dahil değildir.

## PDF
PDF.js 4.10.38 ile metin çıkarılır. Az metin içeren görüntülü sayfalarda Tesseract.js 6.0.1, tesseract.js-core 6.0.0 ve tessdata_fast tur/eng kullanılır. OCR işçisi yerel dil verilerinin kodlarını okuyacak şekilde değiştirildi. Apache 2.0 lisansı HTML içinde bulunur. Şifreli PDF için kilidi açık kopya gerekir. Kısmen taranmış sayfalardaki resimler, el yazısı ve karmaşık sütun düzenleri hatalı veya eksik okunabilir.
