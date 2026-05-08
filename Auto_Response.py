class DigitalFortress:
    """Tự động phản ứng để bảo vệ hệ thống 24/7"""
    def __init__(self, risk_threshold=0.85):
        self.risk_threshold = risk_threshold

    def execute_defense(self, risk_score, source_ip):
        if risk_score >= self.risk_threshold:
            # "Dĩ Dật Đãi Lao": Hệ thống tự động xử lý, hacker sẽ kiệt sức
            return f"DĨ DẬT ĐÃI LAO: Đã tự động chặn IP {source_ip} và thu hồi Token."
        return "Hệ thống đang trong trạng thái an toàn."

# Giả sử điểm bất thường từ AI vượt ngưỡng
fortress = DigitalFortress()
action = fortress.execute_defense(0.92, "103.45.21.9")
print(f"[Hệ Thống] Quyết định: {action}")
