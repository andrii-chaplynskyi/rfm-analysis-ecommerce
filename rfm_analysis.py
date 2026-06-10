import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Генерация данных
np.random.seed(42)

transactions = pd.DataFrame({
    'customer_id': np.random.choice([1,2,3,4,5,6,7,8,9,10], size=200),
    'transaction_date': pd.date_range('2024-01-01', periods=200, freq='D'),
    'revenue': np.random.choice([500, 1000, 1500, 2000, 3000, 5000], size=200, p=[0.3, 0.25, 0.2, 0.15, 0.07, 0.03])
})

# 1. RFM расчёт
today = transactions['transaction_date'].max() + pd.Timedelta(days=1)

rfm = transactions.groupby('customer_id').agg(
    last_purchase=('transaction_date', 'max'),
    frequency=('transaction_date', 'count'),
    monetary=('revenue', 'sum')
).reset_index()

rfm['recency'] = (today - rfm['last_purchase']).dt.days
rfm = rfm.drop('last_purchase', axis=1)

# 2. RFM баллы
rfm['r_score'] = pd.qcut(rfm['recency'], q=4, labels=[4, 3, 2, 1])
rfm['f_score'] = pd.qcut(rfm['frequency'], q=4, labels=[1, 2, 3, 4])
rfm['m_score'] = pd.qcut(rfm['monetary'], q=4, labels=[1, 2, 3, 4])

rfm['rfm_score'] = rfm['r_score'].astype(int) + rfm['f_score'].astype(int) + rfm['m_score'].astype(int)

rfm['segment'] = pd.cut(rfm['rfm_score'],
                        bins=[0, 3, 6, 9, 12],
                        labels=['Lost', 'At Risk', 'Regular', 'VIP'])

# 3. Сохранение результатов
segment_counts = rfm['segment'].value_counts()
print("Распределение клиентов по сегментам:")
print(segment_counts)

revenue_by_segment = rfm.groupby('segment', observed=False)['monetary'].sum()
print("\nВыручка по сегментам:")
print(revenue_by_segment)

# 4. График
segment_counts.plot(kind='bar', color=['red', 'orange', 'green', 'gold'])
plt.title('Распределение клиентов по RFM-сегментам')
plt.xlabel('Сегмент')
plt.ylabel('Количество клиентов')
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('segment_distribution.png')
plt.show()