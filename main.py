class NetflixAccount:
    # --- Class Attributes (Thuộc tính cấp Lớp dùng chung toàn cầu) ---
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        """Constructor: Khởi tạo một tài khoản Netflix mới với Email."""
        self.email = email.strip()
        
        # Áp dụng Đóng gói (Name Mangling) cho thuộc tính nhạy cảm
        self.__password = ""
        self.__plan = "Basic"  # Gói cước mặc định ban đầu là Basic
        self.profiles = []     # Danh sách chứa tên các profile người xem

    # --- Property Getter cho biến password ---
    @property
    def password(self) -> str:
        """Property: Mặt nạ bảo mật, luôn trả về chuỗi đã ẩn danh để chống rò rỉ."""
        return "********"

    # --- Property Setter cho biến password ---
    @password.setter
    def password(self, new_password: str) -> None:
        """Setter (Bẫy 2): Kiểm tra điều kiện độ dài trước khi lưu mật khẩu vào bộ nhớ thực."""
        if len(new_password) < 6:
            raise ValueError("Password is too short! Mật khẩu phải có độ dài ít nhất 6 ký tự.")
        self.__password = new_password

    # --- Property Getter cho biến plan (Read-only) ---
    @property
    def plan(self) -> str:
        """Property Read-only: Chỉ cho phép đọc gói cước, không cung cấp setter từ môi trường ngoài."""
        return self.__plan

    # --- Static Method: Hàm tiện ích kiểm tra cấu trúc Email ---
    @staticmethod
    def validate_email(email: str) -> bool:
        """Static Method: Hàm độc lập kiểm tra email hợp lệ dựa trên ký tự '@' và '.'."""
        return "@" in email and "." in email

    # --- Class Method: Cập nhật chính sách toàn hệ thống ---
    @classmethod
    def update_max_profiles(cls, new_limit: int) -> None:
        """Class Method: Thay đổi giới hạn số lượng Profile trên toàn hệ thống thông qua tham số 'cls'."""
        if new_limit < 1:
            raise ValueError("Giới hạn Profile tối thiểu phải là 1.")
        cls.max_profiles = new_limit

    # --- Instance Methods: Các phương thức nghiệp vụ của riêng đối tượng ---
    def add_profile(self, profile_name: str) -> bool:
        """Chức năng 3 & Bẫy 3: Thêm người xem mới nếu chưa vượt ngưỡng max_profiles."""
        clean_name = profile_name.strip()
        if not clean_name:
            print("[LỖI] Tên người xem không được để trống!")
            return False
            
        # Kiểm tra động dựa trên giới hạn hiện hành của Class
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("[THẤT BẠI] Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return False
            
        self.profiles.append(clean_name)
        return True

    def upgrade_plan(self, new_plan: str) -> bool:
        """Chức năng 4: Cổng tương tác hợp lệ duy nhất để cập nhật gói cước __plan."""
        valid_plans = ["Basic", "Standard", "Premium"]
        # Chuẩn hóa chữ cái đầu để tránh lỗi nhập liệu chữ thường
        formatted_plan = new_plan.strip().title()
        
        if formatted_plan not in valid_plans:
            print(f"[LỖI] Gói cước không hợp lệ! Vui lòng chọn: {', '.join(valid_plans)}")
            return False
            
        self.__plan = formatted_plan
        return True

    def display_info(self) -> None:
        """Chức năng 2: In cấu trúc thông tin tài khoản hiện hành."""
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email tài khoản: {self.email}")
        print(f"Mật khẩu bảo mật: {self.password}")  # Gọi qua property để lấy chuỗi ẩn danh
        print(f"Gói dịch vụ hiện tại: {self.plan}")
        print(f"Danh sách Profile ({len(self.profiles)}/{NetflixAccount.max_profiles}):")
        if not self.profiles:
            print(" -> (Chưa có người xem nào)")
        else:
            for idx, name in enumerate(self.profiles, start=1):
                print(f"  {idx}. {name}")


# --- KHỐI ĐIỀU PHỐI CHƯƠNG TRÌNH TRÊN CLI (MAIN FLOW) ---
def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix (Admin)")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # -------------------------------------------------------------
        # CHỨC NĂNG 1: ĐĂNG KÝ TÀI KHOẢN MỚI
        # -------------------------------------------------------------
        if choice == "1":
            print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
            email_input = input("Nhập Email đăng ký: ").strip()
            
            # Bẫy 1: Sử dụng Static Method để thẩm định định dạng Email đầu vào
            if not NetflixAccount.validate_email(email_input):
                print("[THẤT BẠI] Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                continue
                
            password_input = input("Nhập mật khẩu bảo mật: ")
            
            # Tiến hành tạo thực thể tạm thời
            temp_account = NetflixAccount(email_input)
            
            # Bẫy 2: Đẩy mật khẩu qua setter nằm trong khối try...except để bắt lỗi độ dài
            try:
                temp_account.password = password_input
                # Nếu không ném ra lỗi ValueError, gán tài khoản vào trạng thái đăng nhập hiện hành
                current_account = temp_account
                print("\nChúc mừng! Bạn đã đăng ký tài khoản thành công.")
            except ValueError as e:
                print(f"\n[LỖI BẢO MẬT] Đăng ký thất bại: {e}")

        # -------------------------------------------------------------
        # CHỨC NĂNG 2: XEM THÔNG TIN TÀI KHOẢN
        # -------------------------------------------------------------
        elif choice == "2":
            print("\n--- THÔNG TIN TÀI KHOẢN ---")
            # Bẫy 4: Ngăn chặn thao tác khi chưa có đối tượng
            if current_account is None:
                print("[CẢNH BÁO] Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue
                
            current_account.display_info()

        # -------------------------------------------------------------
        # CHỨC NĂNG 3: THÊM NGƯỜI XEM (PROFILE)
        # -------------------------------------------------------------
        elif choice == "3":
            print("\n--- THÊM NGƯỜI XEM ---")
            if current_account is None:
                print("[CẢNH BÁO] Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue
                
            name_input = input("Nhập tên Profile mới (VD: Bo Me, Con Gai): ")
            
            # Gọi phương thức instance để đối tượng tự kiểm tra logic với Class Attribute
            if current_account.add_profile(name_input):
                print(f">> Thành công: Đã thêm profile '{name_input.strip()}' vào tài khoản.")

        # -------------------------------------------------------------
        # CHỨC NĂNG 4: NÂNGCẤP GÓI CƯỚC
        # -------------------------------------------------------------
        elif choice == "4":
            print("\n--- NÂNG CẤP GÓI CƯỚC ---")
            if current_account is None:
                print("[CẢNH BÁO] Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue
                
            print(f"Gói cước hiện tại của bạn: {current_account.plan}")
            print("Các gói dịch vụ khả dụng: Basic | Standard | Premium")
            plan_input = input("Nhập tên gói muốn thay đổi: ")
            
            if current_account.upgrade_plan(plan_input):
                print(f">> Thành công: Tài khoản của bạn đã được chuyển sang gói '{current_account.plan}'.")

        # -------------------------------------------------------------
        # CHỨC NĂNG 5: CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN ONLY)
        # -------------------------------------------------------------
        elif choice == "5":
            print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")
            print(f"Giới hạn Profile toàn cầu hiện tại: {NetflixAccount.max_profiles}")
            
            try:
                limit_input = int(input("Nhập giới hạn số lượng Profile mới cho toàn hệ thống: "))
                # Gọi Class Method để đồng bộ cấu hình trên toàn bộ Class cấp cao
                NetflixAccount.update_max_profiles(limit_input)
                print(f">> Thông báo: Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}.")
            except ValueError:
                print("[LỖI] Dữ liệu nhập vào phải là một số nguyên hợp lệ!")

        # -------------------------------------------------------------
        # CHỨC NĂNG 6: THOÁT CHƯƠNG TRÌNH
        # -------------------------------------------------------------
        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank & Netflix Account Manager!")
            break
        else:
            print("[CẢNH BÁO] Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()