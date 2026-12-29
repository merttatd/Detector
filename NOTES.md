# Detector 4.0 yöntem ve test notları

Hızlı moddaki sınıflandırıcılar HTML dosyasına gömülüdür. İngilizce için karakter dizileri ve yazım özelliklerini ayrı ayrı öğrenen iki lojistik regresyon modeli 110.370 parça üzerinde eğitildi. Bunlar bağımsız belge sayıları değildir. Türkçe model 8.513 örnekle eğitilen önceki sürümdür.

İngilizcede her cümle için yaklaşık 100, 250 ve 500 kelimelik bağlamlar sırasıyla %64, %24 ve %12 ağırlık alır. Türkçede yaklaşık 85 kelimelik bağlam kullanılır. Derin modda hızlı puanın ağırlığı %82, ModernBERT puanının ağırlığı %18 olur. ±0,85 aralığı belirsizdir. Ağırlıklar ve eşikler deneysel seçimlerdir. Puanlar kalibre edilmiş olasılıklar değildir.

Ayrıntılar panelinde kelime çeşitliliği, cümle uzunluğu değişimi, yan cümle belirteçleri, bağlaçlar, belge ve paragraf puanları yer alır. Derin modda DistilGPT2 ile her bloğun ilk 192 tokenına kadar hesaplanan ortalama kayıpların üstel değeri ve MiniLM ile komşu blokların kosinüs benzerliği gösterilir. Bu iki ek ölçüm sınıflandırmayı değiştirmez. Yan cümle belirteçleri tam bir sözdizimi çözümlemesi sağlamaz. 120 kelimeden uzun cümleler parçalanabilir. Temizleme kısa satırları, tablo ve başlıkları atlayabilir. Kaynakçadan sonraki ekler kapsam dışında kalabilir.

## Yerel karşılaştırma

rasbt/human-vs-ai-50k test bölümünden 600 insan ve 600 AI parçasında tek bağlamlı İngilizce sınıflandırıcı karşılaştırması aşağıdadır. Aynı test kümesi geliştirme sırasında kullanıldı. Sonuçlar bağımsız ürün doğrulaması değildir.

| Sürüm | Doğru | Yanlış | Belirsiz |
|---|---:|---:|---:|
| 3.0 | 1130 | 21 | 49 |
| 4.0 | 1146 | 17 | 37 |

Kontrollü karışım testinde dört adet 125 kelimelik parça birleştirildi. Her düzeyde 25 örnek oluşturuldu. Aynı parçalar farklı düzeylerde tekrar kullanıldı. Bu deney insan eliyle düzenlenmiş metinleri temsil etmez.

| Hedef AI payı | Hızlı mod ortalaması | Ortalama mutlak fark (puan) |
|---|---:|---:|
| %0 | %1,5 | 1,5 |
| %25 | %28,2 | 7,6 |
| %50 | %54,9 | 8,3 |
| %75 | %78,8 | 8,1 |
| %100 | %97,9 | 2,1 |

Aynı AI kaynaklı İngilizce raporun iki ayrı kısa bölümünde derin mod %42 ve %100 AI benzerliği verdi. Derin modun her türde daha başarılı olduğu doğrulanmadı. Güncel modeller, ikinci dilde yazılmış metinler, çeviriler ve düzenlenmiş belgelerde hata olabilir.

## Kaynaklar

- [Human vs AI 50K](https://huggingface.co/datasets/rasbt/human-vs-ai-50k), [HC3](https://huggingface.co/datasets/Hello-SimpleAI/HC3), [Arabic-English-Turkish AI Human Text](https://huggingface.co/datasets/aycabostancioglu/Arabic-English-Turkish-AI-Human-Text)
- [MLSUM](https://huggingface.co/datasets/reciTAL/mlsum), [Turkish Wikipedia](https://huggingface.co/datasets/Mursel/Turkish-wikipedia-10k), [Self Instruct](https://huggingface.co/datasets/CausalLM/GPT-4-Self-Instruct-Turkish), [Turkish Chat](https://huggingface.co/datasets/Quardo/Turkish-Chat_GPT-4O), [Turkish Alpaca](https://huggingface.co/datasets/Quardo/Turkish-Alpaca-GPT-4O-V2)
- [ModernBERT](https://huggingface.co/onnx-community/answerdotai-ModernBERT-base-ai-detector-ONNX), [MiniLM](https://huggingface.co/Xenova/all-MiniLM-L6-v2), [DistilGPT2](https://huggingface.co/Xenova/distilgpt2)
- DOCX okuma için fflate 0.8.2 kullanılır. MIT lisans metni HTML dosyasındadır. Üçüncü taraf kaynaklarının lisans koşulları kendi sayfalarında yer alır. Harici model dosyaları ve eğitim metinleri depoya dahil değildir.
