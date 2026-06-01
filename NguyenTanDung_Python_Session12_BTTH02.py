saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


def normalize_id(account_id: str) -> str:
    return account_id.strip().upper()


def find_account(account_id: str):
    normalized = normalize_id(account_id)
    for acc in saving_accounts:
        if acc["account_id"] == normalized:
            return acc
    return None


def format_account(index: int, acc: dict) -> str:
    return (
        f"{index}. Mã số: {acc['account_id']} | "
        f"Khách hàng: {acc['customer_name']} | "
        f"Số tiền gửi: {acc['balance']} | "
        f"Kỳ hạn: {acc['term_months']} tháng | "
        f"Lãi suất: {acc['interest_rate']}%/năm | "
        f"Trạng thái: {acc['status']}"
    )


def view_all_accounts():
    print("\nDanh sách số tiết kiệm:")
    if not saving_accounts:
        print("Danh sách số tiết kiệm hiện đang trống")
        return
    for i, acc in enumerate(saving_accounts, start=1):
        print(format_account(i, acc))


def open_new_account():
    print("\n--- Mở sổ tiết kiệm mới ---")

    # Nhập và chuẩn hoá mã số
    raw_id = input("Nhập mã số tiết kiệm: ")
    account_id = normalize_id(raw_id)

    # Kiểm tra mã số đã tồn tại chưa
    if find_account(account_id):
        print("Mã số tiết kiệm đã tồn tại!")
        return

    # Nhập tên khách hàng, không được để trống
    customer_name = input("Nhập tên khách hàng: ").strip()
    if not customer_name:
        print("Tên khách hàng không được để trống")
        return

    # Nhập số tiền gửi, phải là số nguyên dương
    try:
        balance = int(input("Nhập số tiền gửi: "))
        if balance <= 0:
            raise ValueError
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    # Nhập kỳ hạn, phải là số nguyên dương
    try:
        term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
        if term_months <= 0:
            raise ValueError
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    # Nhập lãi suất, phải là số thực lớn hơn 0
    try:
        interest_rate = float(input("Nhập lãi suất năm: "))
        if interest_rate <= 0:
            raise ValueError
    except ValueError:
        print("Lãi suất không hợp lệ!")
        return

    new_account = {
        "account_id": account_id,
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "status": "active"
    }
    saving_accounts.append(new_account)
    print(f"Đã mở sổ tiết kiệm {account_id} thành công!")


def update_account():
    print("\n--- Cập nhật thông tin sổ tiết kiệm ---")

    raw_id = input("Nhập mã số tiết kiệm cần cập nhật: ")
    account_id = normalize_id(raw_id)

    acc = find_account(account_id)
    if not acc:
        print("Không tìm thấy mã số tiết kiệm!")
        return

    # Chỉ cho phép cập nhật sổ đang active
    if acc["status"] != "active":
        print("Không thể cập nhật số tiết kiệm đã tất toán!")
        return

    # Nhập tên mới, không được để trống
    customer_name = input("Nhập tên khách hàng mới: ").strip()
    if not customer_name:
        print("Tên khách hàng không được để trống")
        return

    # Nhập số tiền mới, phải là số nguyên dương
    try:
        balance = int(input("Nhập số tiền gửi mới: "))
        if balance <= 0:
            raise ValueError
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    # Nhập kỳ hạn mới, phải là số nguyên dương
    try:
        term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
        if term_months <= 0:
            raise ValueError
    except ValueError:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    # Nhập lãi suất mới, phải là số thực lớn hơn 0
    try:
        interest_rate = float(input("Nhập lãi suất năm mới: "))
        if interest_rate <= 0:
            raise ValueError
    except ValueError:
        print("Lãi suất không hợp lệ!")
        return

    # Ghi đè thông tin mới vào sổ
    acc["customer_name"] = customer_name
    acc["balance"] = balance
    acc["term_months"] = term_months
    acc["interest_rate"] = interest_rate
    print(f"Đã cập nhật thông tin sổ tiết kiệm {account_id} thành công!")


def close_account():
    print("\n--- Tất toán/Xoá sổ tiết kiệm ---")

    raw_id = input("Nhập mã số tiết kiệm cần tất toán/xóa: ")
    account_id = normalize_id(raw_id)

    acc = find_account(account_id)
    if not acc:
        print("Không tìm thấy mã số tiết kiệm!")
        return

    # Cập nhật trạng thái sang closed (giữ lại để phục vụ lịch sử)
    acc["status"] = "closed"
    print(f"Đã tất toán sổ tiết kiệm {account_id}.")


def calculate_interest():
    print("\n--- Tính lãi dự kiến khi đến hạn ---")

    raw_id = input("Nhập mã số tiết kiệm cần tính lãi: ")
    account_id = normalize_id(raw_id)

    acc = find_account(account_id)
    if not acc:
        print("Không tìm thấy mã số tiết kiệm!")
        return

    # Chỉ tính cho sổ đang active
    if acc["status"] != "active":
        print("Không thể tác với số tiết kiệm đã tất toán")
        return

    # Công thức: Tiền lãi = Số tiền gửi * Lãi suất năm / 100 * Kỳ hạn gửi / 12
    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
    total = acc["balance"] + interest

    print(f"Tiền lãi dự kiến: {interest:,.0f} VNĐ")
    print(f"Tổng tiền nhận khi đến hạn: {total:,.0f} VNĐ")

def check_early_withdrawal():

    print("\n--- Kiểm tra điều kiện rút trước hạn ---")

    raw_id = input("Nhập mã số tiết kiệm cần kiểm tra: ")
    account_id = normalize_id(raw_id)

    acc = find_account(account_id)
    if not acc:
        print("Không tìm thấy mã số tiết kiệm!")
        return

    # Chỉ kiểm tra cho sổ đang active
    if acc["status"] != "active":
        print("Không thể tác với số tiết kiệm đã tất toán")
        return

    # Nhập số tháng thực gửi, phải là số nguyên dương
    try:
        actual_months = int(input("Nhập số tháng thực gửi: "))
        if actual_months <= 0:
            raise ValueError
    except ValueError:
        print("Số tháng thực gửi không hợp lệ!")
        return

    # Xác định lãi suất áp dụng theo điều kiện rút trước hạn
    if actual_months < acc["term_months"]:
        applied_rate = 0.5  # Lãi suất không kỳ hạn cố định
        print("Đủ điều kiện rút trước hạn. Áp dụng lãi suất không kỳ hạn 0.5%/năm.")
    else:
        applied_rate = acc["interest_rate"]  # Hưởng lãi suất ban đầu
        print("Đủ kỳ hạn. Áp dụng lãi suất ban đầu của sổ.")

    # Tính tiền lãi thực nhận và tổng tiền
    actual_interest = acc["balance"] * applied_rate / 100 * actual_months / 12
    total = acc["balance"] + actual_interest

    print(f"Tiền lãi thực nhận: {actual_interest:,.0f} VNĐ")
    print(f"Tổng tiền thực nhận: {total:,.0f} VNĐ")

def print_menu():
    print("\n====== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK ======")
    print("1. Xem danh sách số tiết kiệm")
    print("2. Mở số tiết kiệm mới")
    print("3. Cập nhật thông tin số tiết kiệm")
    print("4. Tất toán hoặc xóa số tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")


def main():
    while True:
        print_menu()
        choice = input("Nhập lựa chọn: ").strip()

        if choice == "1":
            view_all_accounts()
        elif choice == "2":
            open_new_account()
        elif choice == "3":
            update_account()
        elif choice == "4":
            close_account()
        elif choice == "5":
            calculate_interest()
        elif choice == "6":
            check_early_withdrawal()
        elif choice == "7":
            print("Thoát chương trình. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")


if __name__ == "__main__":
    main()