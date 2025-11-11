import pandas as pd
from datetime import timedelta

# ====================================================================
# 🎯 ADIM 1.1: Veri Yükleme ve Tarih Formatlama
# ====================================================================

# Veriyi yükleme ve kodlama hatası çözümü
df = pd.read_csv('Superstore_Sales.csv', encoding='latin-1')

# 🔥 Monetary değerlerinin yanlış çıkmasını engellemek için:
# Sales sütununu önce string olarak alıp , ve $ vb. karakterleri temizliyoruz
df['Sales'] = (
    df['Sales']
    .astype(str)
    .str.replace(",", "")     # 1,200 -> 1200
    .str.replace("$", "")     # $1200 -> 1200
    .str.replace(" ", "")     # olası boşlukları temizle
)

# Float’a dönüştürme (kritik adım)
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')

# Order Date'i datetime formatına çevirme
df['Order Date'] = pd.to_datetime(df['Order Date'])


# ====================================================================
# 🎯 ADIM 2.1: RFM Metriklerini Hesaplama (R, F, M)
# ====================================================================

# Analiz Referans Tarihi Belirleme (En son tarihten 1 gün sonrası)
max_date = df['Order Date'].max()
reference_date = max_date + timedelta(days=1)

# Customer ID bazında gruplayarak R, F ve M metriklerini hesaplama
rfm_df = df.groupby('Customer ID').agg(
    # Recency (R): Son sipariş ile bugünün farkı
    R=('Order Date', lambda x: (reference_date - x.max()).days),

    # Frequency (F): Sipariş sayısı
    F=('Order ID', 'nunique'),

    # Monetary (M): Toplam harcama
    M=('Sales', 'sum')
).reset_index()

# Sütun isimlerini kesinleştirme
rfm_df.columns = ['Customer ID', 'R', 'F', 'M']


# ====================================================================
# 🎯 ADIM 3.1: RFM Skorlama
# ====================================================================

# R_Score: Düşük R iyidir (ters sıralama)
rfm_df['R_Score'] = pd.qcut(rfm_df['R'], 5, labels=[5, 4, 3, 2, 1])

# F_Score: Yüksek F iyidir
rfm_df['F_Score'] = pd.qcut(rfm_df['F'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])

# M_Score: Yüksek M iyidir
rfm_df['M_Score'] = pd.qcut(rfm_df['M'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])

# Birleşik skor
rfm_df['RFM_Score'] = rfm_df['R_Score'].astype(str) + rfm_df['F_Score'].astype(str) + rfm_df['M_Score'].astype(str)


# ====================================================================
# 🎯 ADIM 4.1: Segment Adlarını Atama
# ====================================================================

def rfm_segment(df):
    R = int(df['R_Score'])
    F = int(df['F_Score'])
    M = int(df['M_Score'])

    if R == 5 and F == 5 and M == 5:
        return '01_Champions'
    elif R >= 4 and F >= 4:
        return '02_Loyal Customers'
    elif R >= 4 and M >= 4:
        return '03_Promising'
    elif R >= 3 and F >= 3:
        return '04_Potential Loyalists'
    elif R >= 3 and F <= 2:
        return '05_New Customers'
    elif R <= 2 and F >= 3:
        return '06_At Risk'
    elif R <= 2 and M <= 2:
        return '07_Hibernating'
    else:
        return '08_Need Attention'

# Segmentasyon fonksiyonunu uygulama
rfm_df['RFM_Segment'] = rfm_df.apply(rfm_segment, axis=1)


# ====================================================================
# 🎯 ADIM 5: Power BI İçin CSV Export
# ====================================================================

rfm_csv_content = rfm_df.to_csv(index=False)
print("\n--- ✅ RFM Segmentation Table (FOR POWER BI) ---")
print("DATASET NAME: RFM_Segmentation")
print(rfm_csv_content)
