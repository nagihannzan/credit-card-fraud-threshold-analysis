import pandas as pd
transactions = [
    {"transaction_id": "TX001", "amount": 120, "channel": "pos", "country": "TR", "is_international": 0, "hour": 14, "actual_label": 0, "risk_score": 0.08},
    {"transaction_id": "TX002", "amount": 1850, "channel": "online", "country": "TR", "is_international": 0, "hour": 23, "actual_label": 1, "risk_score": 0.81},
    {"transaction_id": "TX003", "amount": 75, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 10, "actual_label": 0, "risk_score": 0.12},
    {"transaction_id": "TX004", "amount": 4200, "channel": "online", "country": "US", "is_international": 1, "hour": 2, "actual_label": 1, "risk_score": 0.93},
    {"transaction_id": "TX005", "amount": 250, "channel": "pos", "country": "TR", "is_international": 0, "hour": 16, "actual_label": 0, "risk_score": 0.05},
    {"transaction_id": "TX006", "amount": 430, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 11, "actual_label": 0, "risk_score": 0.14},
    {"transaction_id": "TX007", "amount": 90, "channel": "pos", "country": "TR", "is_international": 0, "hour": 9, "actual_label": 0, "risk_score": 0.03},
    {"transaction_id": "TX008", "amount": 3200, "channel": "online", "country": "GB", "is_international": 1, "hour": 3, "actual_label": 1, "risk_score": 0.89},
    {"transaction_id": "TX009", "amount": 560, "channel": "online", "country": "TR", "is_international": 0, "hour": 13, "actual_label": 0, "risk_score": 0.19},
    {"transaction_id": "TX010", "amount": 180, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 15, "actual_label": 0, "risk_score": 0.07},
    {"transaction_id": "TX011", "amount": 720, "channel": "pos", "country": "TR", "is_international": 0, "hour": 18, "actual_label": 0, "risk_score": 0.21},
    {"transaction_id": "TX012", "amount": 2500, "channel": "online", "country": "RU", "is_international": 1, "hour": 1, "actual_label": 1, "risk_score": 0.86},
    {"transaction_id": "TX013", "amount": 340, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 12, "actual_label": 0, "risk_score": 0.11},
    {"transaction_id": "TX014", "amount": 110, "channel": "pos", "country": "TR", "is_international": 0, "hour": 17, "actual_label": 0, "risk_score": 0.06},
    {"transaction_id": "TX015", "amount": 890, "channel": "online", "country": "TR", "is_international": 0, "hour": 20, "actual_label": 0, "risk_score": 0.28},
    {"transaction_id": "TX016", "amount": 65, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 8, "actual_label": 0, "risk_score": 0.04},
    {"transaction_id": "TX017", "amount": 5100, "channel": "online", "country": "DE", "is_international": 1, "hour": 4, "actual_label": 1, "risk_score": 0.97},
    {"transaction_id": "TX018", "amount": 275, "channel": "pos", "country": "TR", "is_international": 0, "hour": 19, "actual_label": 0, "risk_score": 0.09},
    {"transaction_id": "TX019", "amount": 630, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 14, "actual_label": 0, "risk_score": 0.16},
    {"transaction_id": "TX020", "amount": 150, "channel": "pos", "country": "TR", "is_international": 0, "hour": 10, "actual_label": 0, "risk_score": 0.05},
    {"transaction_id": "TX021", "amount": 980, "channel": "online", "country": "TR", "is_international": 0, "hour": 21, "actual_label": 0, "risk_score": 0.31},
    {"transaction_id": "TX022", "amount": 210, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 16, "actual_label": 0, "risk_score": 0.08},
    {"transaction_id": "TX023", "amount": 390, "channel": "pos", "country": "TR", "is_international": 0, "hour": 13, "actual_label": 0, "risk_score": 0.13},
    {"transaction_id": "TX024", "amount": 2900, "channel": "online", "country": "FR", "is_international": 1, "hour": 0, "actual_label": 1, "risk_score": 0.91},
    {"transaction_id": "TX025", "amount": 85, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 11, "actual_label": 0, "risk_score": 0.03},
    {"transaction_id": "TX026", "amount": 1150, "channel": "online", "country": "TR", "is_international": 0, "hour": 17, "actual_label": 0, "risk_score": 0.25},
    {"transaction_id": "TX027", "amount": 460, "channel": "pos", "country": "TR", "is_international": 0, "hour": 15, "actual_label": 0, "risk_score": 0.12},
    {"transaction_id": "TX028", "amount": 195, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 9, "actual_label": 0, "risk_score": 0.06},
    {"transaction_id": "TX029", "amount": 780, "channel": "online", "country": "TR", "is_international": 0, "hour": 12, "actual_label": 0, "risk_score": 0.18},
    {"transaction_id": "TX030", "amount": 310, "channel": "pos", "country": "TR", "is_international": 0, "hour": 18, "actual_label": 0, "risk_score": 0.10},
    {"transaction_id": "TX031", "amount": 145, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 14, "actual_label": 0, "risk_score": 0.05},
    {"transaction_id": "TX032", "amount": 670, "channel": "pos", "country": "TR", "is_international": 0, "hour": 20, "actual_label": 0, "risk_score": 0.17},
    {"transaction_id": "TX033", "amount": 2300, "channel": "online", "country": "TR", "is_international": 0, "hour": 2, "actual_label": 0, "risk_score": 0.42},
    {"transaction_id": "TX034", "amount": 520, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 13, "actual_label": 0, "risk_score": 0.15},
    {"transaction_id": "TX035", "amount": 95, "channel": "pos", "country": "TR", "is_international": 0, "hour": 7, "actual_label": 0, "risk_score": 0.04},
    {"transaction_id": "TX036", "amount": 840, "channel": "online", "country": "TR", "is_international": 0, "hour": 19, "actual_label": 0, "risk_score": 0.23},
    {"transaction_id": "TX037", "amount": 1600, "channel": "online", "country": "TR", "is_international": 0, "hour": 22, "actual_label": 1, "risk_score": 0.84},
    {"transaction_id": "TX038", "amount": 220, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 10, "actual_label": 0, "risk_score": 0.07},
    {"transaction_id": "TX039", "amount": 410, "channel": "pos", "country": "TR", "is_international": 0, "hour": 16, "actual_label": 0, "risk_score": 0.12},
    {"transaction_id": "TX040", "amount": 135, "channel": "mobile", "country": "TR", "is_international": 0, "hour": 12, "actual_label": 0, "risk_score": 0.05}
]
df = pd.DataFrame(transactions)
ilk_len = len(df)
def validate_transaction(df):
    invalid_amount = df["amount"]<0
    if invalid_amount.any():
        print("Hatalı amount değeri!")
        print(df[invalid_amount])
        df = df.drop(df[invalid_amount].index)
    invalid_hour = (df["hour"] < 0) | (df["hour"] > 23)
    if invalid_hour.any():
        print("Hatalı hour değeri!")
        print(df[invalid_hour])
        df = df.drop(df[invalid_hour].index)
    invalid_act_label = ~df['actual_label'].isin([0, 1])
    if invalid_act_label.any():
        print("Hatalı actual_label değeri!")
        print(df[invalid_act_label])
        df = df.drop(df[invalid_act_label].index)
    invalid_international = ~df["is_international"].isin([0, 1])
    if invalid_international.any():
        print("Hatalı is_international değeri!")
        print(df[invalid_international])
        df = df.drop(df[invalid_international].index)
    invalid_risk_score = ~df["risk_score"].between(0, 1)
    if invalid_risk_score.any():
        print("Hatali risk_score değeri!")
        print(df[invalid_risk_score])
        df = df.drop(df[invalid_risk_score].index)
    duplicate_ids = df["transaction_id"].duplicated()
    if duplicate_ids.any():
        print("Tekrarlanan transaction ID değerleri:")
        print(df.loc[duplicate_ids, "transaction_id"])
        df = df.drop(df[duplicate_ids].index)
    print("Veri kontrolü tamamlandı.")
    return df
def filter_valid_transactions(df):
    df.info()
def veri_ozet(df, son_len, ilk_len):
    print("Toplam işlem sayısı: ", len(df))
    gercek_normal = (df["actual_label"] == 0).sum()
    print("Gerçek normal sayısı: ", gercek_normal)
    gercek_dolandiricilik = (df["actual_label"] == 1).sum()
    print("Gerçek dolandırıcılık sayısı: ", gercek_dolandiricilik)
    dolandiricilik_yuzde = gercek_dolandiricilik / (gercek_dolandiricilik + gercek_normal) * 100
    print("Dolandırıcılık oranı yüzdesi: %", dolandiricilik_yuzde)
    gecersiz = ilk_len - son_len
    print("Geçersiz kayıt sayısı: ", gecersiz)
def predict_by_threshold(df, threshold):
    predicts = []
    for score in df["risk_score"]:
        if score >= threshold:
            predicts.append(1)
        else:
            predicts.append(0)
    return predicts
def calculate_confusion_matrix_components(actuals, predicts):
    tp = 0
    fp = 0
    tn = 0
    fn = 0
    for i in range(len(actuals)):
        if actuals.iloc[i] == 1 and predicts[i] == 1:
            tp += 1
        if actuals.iloc[i] == 0 and predicts[i] == 1:
            fp += 1
        if actuals.iloc[i] == 0 and predicts[i] == 0:
            tn += 1
        if actuals.iloc[i] == 1 and predicts[i] == 0:
            fn += 1
    return tp, fp, tn, fn
def calculate_classification_metrics(tp, fp, tn, fn):
    accuracy = (tp+tn)/(tp+tn+fp+fn) if (tp+tn+fp+fn) != 0 else 0
    precision = tp/(tp+fp) if (tp+fp) != 0 else 0
    recall = tp/(tp+fn) if (tp+fn) != 0 else 0
    f1_score = 2*precision*recall/(precision+recall) if (precision+recall) != 0 else 0
    return accuracy, precision, recall, f1_score
def calculate_roc_points(tp, fp, tn, fn):
    tpr = tp / (tp + fn) if (tp + fn) > 0 else 0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    return tpr, fpr
def calculate_auc(roc_points):
    roc_points = [(0, 0)] + roc_points + [(1, 1)]
    roc_points = sorted(roc_points, key=lambda x: x[0])
    auc = 0
    for i in range(len(roc_points) - 1):
        fpr1, tpr1 = roc_points[i]
        fpr2, tpr2 = roc_points[i + 1]
        auc += ((tpr1 + tpr2) / 2) * (fpr2 - fpr1)
    return auc
def evaluate_thresholds(transactions, thresholds):
    results = []
    for threshold in thresholds:
        predicts = predict_by_threshold(transactions, threshold)
        tp, fp, tn, fn = calculate_confusion_matrix_components(transactions["actual_label"], predicts)
        accuracy, precision, recall, f1_score = calculate_classification_metrics(tp, fp, tn, fn)
        tpr, fpr = calculate_roc_points(tp, fp, tn, fn)
        results.append({
            "threshold": threshold,
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1_score": f1_score,
            "tpr": tpr,
            "fpr": fpr
        })
    return pd.DataFrame(results)
print("Hazır veri seti kontrol ediliyor...")
df = validate_transaction(df)
filter_valid_transactions(df)
son_len = len(df)
veri_ozet(df, son_len, ilk_len)
predicts_3 = predict_by_threshold(df, 0.30)
print(predicts_3)
predicts_5 = predict_by_threshold(df, 0.50)
print(predicts_5)
predicts_7 = predict_by_threshold(df, 0.70)
print(predicts_7)
tp3, fp3, tn3, fn3 = calculate_confusion_matrix_components(df["actual_label"], predicts_3)
print(" tp/fp/tn/fn 0.3:",tp3,fp3,tn3,fn3)
tp5, fp5, tn5, fn5 = calculate_confusion_matrix_components(df["actual_label"], predicts_5)
print(" tp/fp/tn/fn 0.5:",tp5,fp5, tn5, fn5)
tp7, fp7, tn7, fn7 = calculate_confusion_matrix_components(df["actual_label"], predicts_7)
print(" tp/fp/tn/fn 0.7:",tp7, fp7, tn7, fn7)
accuracy3, precision3, recall3, f1_score3 = calculate_classification_metrics(tp3, fp3, tn3, fn3)
print("Threshold: 0.3")
print(f"Accuracy: {accuracy3:.2f}")
print(f"Precision: {precision3}")
print(f"Recall: {recall3:.2f}")
print(f"F1 Skoru: {f1_score3:.2f}")
accuracy5, precision5, recall5, f1_score5 = calculate_classification_metrics(tp5, fp5, tn5, fn5)
print("Threshold: 0.5")
print(f"Accuracy: {accuracy5:.2f}")
print(f"Precision: {precision5}")
print(f"Recall: {recall5:.2f}")
print(f"F1 Skoru: {f1_score5:.2f}")
accuracy7, precision7, recall7, f1_score7 = calculate_classification_metrics(tp7, fp7, tn7, fn7)
print("Threshold: 0.7")
print(f"Accuracy: {accuracy7:.2f}")
print(f"Precision: {precision7}")
print(f"Recall: {recall7:.2f}")
print(f"F1 Skoru: {f1_score7:.2f}")
tpr3, fpr3 = calculate_roc_points(tp3, fp3, tn3, fn3)
tpr5, fpr5 = calculate_roc_points(tp5, fp5, tn5, fn5)
tpr7, fpr7 = calculate_roc_points(tp7, fp7, tn7, fn7)
roc_points = [
    (fpr3, tpr3),
    (fpr5, tpr5),
    (fpr7, tpr7)
]
print(f"0.3 TPR (True Positive Rate / Duyarlılık): {tpr3:.2f}")
print(f"0.3 FPR (False Positive Rate / Yanlış Pozitif Oranı): {fpr3:.2f}")
print(f"0.5 TPR (True Positive Rate / Duyarlılık): {tpr5:.2f}")
print(f"0.5 FPR (False Positive Rate / Yanlış Pozitif Oranı): {fpr5:.2f}")
print(f"0.7 TPR (True Positive Rate / Duyarlılık): {tpr7:.2f}")
print(f"0.7 FPR (False Positive Rate / Yanlış Pozitif Oranı): {fpr7:.2f}")
auc = calculate_auc(roc_points)
print(f"AUC Skoru: {auc:.2f}")
thresholds = [0.3, 0.5, 0.7]
comparison = evaluate_thresholds(df, thresholds)
print(comparison)
print("\nMODEL DEĞERLENDİRMESİ")
best_result = comparison.loc[comparison["f1_score"].idxmax()]
print(f"En uygun threshold: {best_result['threshold']}")
print(f"En yüksek F1 skoru: {best_result['f1_score']:.2f}")
if best_result["f1_score"] == 1:
    print("Model, seçilen eşikte tüm işlemleri doğru sınıflandırmıştır.")
if best_result["recall"] == 1:
    print("Gerçek dolandırıcılık işlemlerinin tamamı tespit edilmiştir.")
if best_result["fpr"] == 0:
    print("Normal işlemler yanlışlıkla dolandırıcılık olarak işaretlenmemiştir.")
if best_result["precision"] == 1:
    print("Dolandırıcılık olarak tahmin edilen işlemlerin tamamı gerçekten dolandırıcılıktır.")
if best_result["accuracy"] >= 0.90:
    print("Modelin genel doğruluk oranı oldukça yüksektir.")
print("""
GENEL MODEL DEĞERLENDİRMESİ

1. Accuracy tek başına yeterli değildir. Çünkü dolandırıcılık
işlemlerini kaçırma oranını göstermez. Precision ve Recall da incelenmelidir.

2. Threshold düştükçe Recall artabilir ancak normal işlemlerin
yanlışlıkla dolandırıcılık olarak işaretlenme riski de artar.
Bu nedenle Precision ve Recall arasında denge kurulmalıdır.

3. AUC, modelin normal ve dolandırıcılık işlemlerini ayırt etme
başarısını gösterir. AUC değerinin 1.00 olması başarılı ayrımı ifade eder.

4. Banka için 0.5 threshold en mantıklı seçimdir. Çünkü tüm
dolandırıcılık işlemlerini yakalamış ve normal işlemleri yanlış
sınıflandırmamıştır. Ayrıca 0.7 ile aynı performansı göstermiştir.
""")
print("""
========== İŞ ODAKLI KARAR ÖNERİSİ ==========

1. Banka için önerilen threshold: 0.5

2. Öneri gerekçesi:
Accuracy, Precision, Recall ve F1 Score değerleri 1.00'dır.
FPR değeri 0'dır. Yani yanlış alarm oluşmamıştır.

3. Dolandırıcılık işlemlerini kaçırmamak için:
0.3, 0.5 ve 0.7 eşiklerinin tamamında Recall 1.00'dır.
Üçü de tüm dolandırıcılık işlemlerini yakalamıştır.

4. Yanlış alarmı azaltmak için:
0.5 ve 0.7 eşikleri öne çıkar.
Her ikisinde de FPR 0'dır ve normal işlemler yanlış
sınıflandırılmamıştır.

SONUÇ:
Mevcut veri setinde 0.5 threshold, yüksek tespit başarısı
ve düşük yanlış alarm oranı nedeniyle önerilmektedir.
""")
