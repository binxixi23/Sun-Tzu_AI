import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

# "Biết Ta": Huấn luyện AI hiểu nhịp điệu của người dùng hợp lệ
def build_immune_model():
    model = Sequential([
        # Nhìn vào chuỗi 10 hành động gần nhất (thời gian, loại request, dung lượng)
        LSTM(64, input_shape=(10, 3), return_sequences=True),
        Dropout(0.2),
        LSTM(32),
        Dense(1, activation='sigmoid') # Trả về điểm "bất thường"
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy')
    return model

# Mô phỏng dữ liệu hành vi (Normal Behavior)
# 1 sample, 10 steps, 3 features
normal_activity = np.random.rand(1, 10, 3) 
model = build_immune_model()
anomaly_score = model.predict(normal_activity)

print(f"[Tri Bỉ Tri Kỷ] Điểm bất thường hành vi: {anomaly_score[0][0]:.4f}")
