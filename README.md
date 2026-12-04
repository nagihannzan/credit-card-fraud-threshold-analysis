# 💳 Kredi Kartı İşlemlerinde Dolandırıcılık Risk Modelini Değerlendirme ve Eşik Seçimi

## 📌 Proje Hakkında

Bu projede, kredi kartı işlemlerindeki dolandırıcılık riskini değerlendirmek ve farklı threshold (eşik) değerlerinin sınıflandırma performansına etkisini incelemek amaçlanmıştır.

Python ve Pandas kullanılarak oluşturulan sentetik işlem verileri üzerinde veri doğrulama, risk skoruna dayalı tahmin, performans metrikleri hesaplama ve threshold karşılaştırması yapılmıştır.

## 🛠️ Kullanılan Teknolojiler

- Python
- Pandas

## 📊 Veri Seti

Projede 40 adet sentetik kredi kartı işlemi bulunmaktadır.

Kullanılan değişkenler:

- `transaction_id`: İşlem numarası
- `amount`: İşlem tutarı
- `channel`: İşlem kanalı
- `country`: İşlemin gerçekleştiği ülke
- `is_international`: Uluslararası işlem bilgisi
- `hour`: İşlem saati
- `actual_label`: Gerçek işlem sınıfı (0: Normal, 1: Dolandırıcılık)
- `risk_score`: İşlemin dolandırıcılık risk skoru

## ⚙️ Projede Gerçekleştirilen İşlemler

**1. Veri Doğrulama**
- Negatif işlem tutarlarının kontrolü
- Saat değerlerinin 0-23 aralığında kontrol edilmesi
- Etiket ve risk skorlarının doğrulanması
- Tekrarlanan işlem numaralarının kontrolü

**2. Veri Özeti**
- Toplam işlem sayısının hesaplanması
- Normal ve dolandırıcılık işlemlerinin sayılması
- Dolandırıcılık oranının hesaplanması

**3. Threshold Tabanlı Tahmin**

Üç farklı eşik değeri kullanılarak tahminler oluşturulmuştur:

- 0.3
- 0.5
- 0.7

Risk skoru eşik değerine eşit veya yüksek olduğunda işlem dolandırıcılık olarak sınıflandırılmıştır.

**4. Performans Metrikleri**

Model sonuçlarını değerlendirmek için aşağıdaki metrikler hesaplanmıştır:

- Accuracy
- Precision
- Recall
- F1 Score
- TPR (True Positive Rate)
- FPR (False Positive Rate)

Ayrıca TP, FP, TN ve FN değerleri hesaplanarak sınıflandırma sonuçları incelenmiştir.

**5. ROC ve AUC Analizi**

ROC noktaları oluşturulmuş ve Trapezoid yöntemi kullanılarak AUC hesaplanmıştır.

**6. Threshold Karşılaştırması ve Karar Önerisi**

Farklı eşik değerlerinin performansları karşılaştırılmış, sonuçlar Pandas DataFrame yapısında toplanmış ve banka açısından uygun threshold değerlendirilmiştir.

## 📈 Sonuçlar

| Metrik | 0.3 | 0.5 | 0.7 |
|---|---:|---:|---:|
| Accuracy | 0.95 | 1.00 | 1.00 |
| Precision | 0.78 | 1.00 | 1.00 |
| Recall | 1.00 | 1.00 | 1.00 |
| F1 Score | 0.88 | 1.00 | 1.00 |

AUC değeri mevcut ROC noktalarıyla yapılan hesaplamada 1.00 olarak elde edilmiştir.

### 💡 İş Odaklı Değerlendirme

- 0.3 threshold değerinde bütün dolandırıcılık işlemleri yakalanmış ancak bazı normal işlemler yanlış sınıflandırılmıştır.
- 0.5 ve 0.7 eşiklerinde tüm işlemler doğru sınıflandırılmıştır.
- Banka için 0.5 threshold değeri önerilmiştir. Çünkü 0.7 ile aynı performansı sağlarken daha düşük risk skorlarını da dolandırıcılık olarak değerlendirmektedir.

## 🎯 Projenin Amacı

Bu proje ile sınıflandırma performans metriklerini kullanarak model sonuçlarını yorumlama, farklı threshold değerlerini karşılaştırma ve veri odaklı iş kararları üretme becerilerinin geliştirilmesi hedeflenmiştir.

## ⚠️ Not

Projede kullanılan veri seti sentetiktir ve risk skorları hazır olarak verilmiştir. Çalışma, eğitilmiş bir makine öğrenmesi modelinden ziyade threshold tabanlı sınıflandırma ve performans değerlendirme uygulamasıdır. Elde edilen sonuçlar gerçek bankacılık sistemlerinin performansını temsil etmez.
