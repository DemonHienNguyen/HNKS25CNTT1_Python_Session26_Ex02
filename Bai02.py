from abc import ABC, abstractmethod
 # Lớp cha: Khuôn mẫu Tướng (Nhưng không dùng thư viện ABC)
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        # Ném ra lỗi nếu lớp con quên ghi đè hàm này
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")

# Lớp con 1: Pháp Sư (Code đúng)
class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

# Lớp con 2: Sát Thủ (Lỗi thiết kế)
class Assassin(Hero):
    # Lập trình viên quên ghi đè use_ultimate(), tự chế ra hàm mới
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

# --- KỊCH BẢN LỖI RUNTIME ---
print("--- LOADING TRẬN ĐẤU ---")
# Việc khởi tạo Sát Thủ diễn ra trót lọt, không hề có cảnh báo nào!
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
# Vòng lặp Đa hình (Polymorphism)
for hero in team_heroes:
    hero.use_ultimate()
    
""" 
    PHÂN TÍCH LỖI: 
    1. VÒNG LẶP FOR HERO IN TEAM_HERO THỂ HIỆN TÍNH ĐA HÌNH
    LÀ MỖI NHÂN VẬT ĐỀU CÓ MỘT CHIÊU CUỐI KHÁC BIỆT MẶC DÙ CÙNG MỘT PHƯƠNG THỨC
    2. VỚI ĐOẠN CODE CŨ KHI KHÔNG DÙNG THƯ VIỆN ABC
    => ĐỐI TỰNG VẤN TẠO THÀNH CÔNG VÀ ĐƯA VÀ TRẬN ĐẤU NHWUNG DO KHÔNG ĐẶT CÙNG MỘT PHƯƠNG THỨC
    NÊN BÁO LỖI !
    3. KHI DÙNG IMPORT KÈM VỚI DECORATION NẾU ớp Assassin vẫn ngoan cố không ghi đè hàm use_ultimate(), thì 
    lỗi sẽ văng ra vào thời điểm trước khi vào trận đấu !
    4. NGUYÊN LÝ FAIL FAST DDUEOWCJ THỂ HIỆN JKHI TA ÁP DỤNG VÀ ABSTRAC BASE CLASSES LÀ
    KHI LỖI THÌ SẼ KẾT THỨC CHƯƠNG TRÌNH LUÔN !
"""