import re

class StrategyAttacker:
    """Đánh vào mưu đồ của đối phương ngay từ bước thăm dò"""
    def __init__(self):
        self.signatures = {
            "SQL_Injection": r"('|\"|--|union|select|drop)",
            "Path_Traversal": r"(\.\.\/|\.\.\\)",
            "Command_Injection": r"(;|\&|\||`|\$)"
        }

    def detect_intent(self, log_data):
        for threat, pattern in self.signatures.items():
            if re.search(pattern, log_data, re.IGNORECASE):
                return f"PHẠT MƯU: Phát hiện mưu đồ {threat}!"
        return "Tình trạng: Bình thường."

# Giả lập một Log entry từ Hacker
hacker_log = "GET /api/v1/users?id=1' OR '1'='1"
detector = StrategyAttacker()
print(f"[Phạt Mưu] Kết quả phân tích: {detector.detect_intent(hacker_log)}")
