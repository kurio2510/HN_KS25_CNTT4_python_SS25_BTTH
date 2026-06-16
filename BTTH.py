# (1) Phân tích và thiết kế giải pháp
# Thiết kế lớp BankAccount
# Class Attributes
# bank_name = "Vietcombank": Tên ngân hàng dùng chung cho mọi tài khoản.
# transaction_fee = 2000: Phí giao dịch dùng chung cho mọi tài khoản.
# Instance Attributes
# account_number: Số tài khoản.
# _account_name: Tên chủ tài khoản.
# __balance: Số dư tài khoản (private để không cho sửa trực tiếp từ bên ngoài)

# Property
# balance: Chỉ cho phép đọc số dư, không có setter
# account_name: Có getter và setter
# Tự động xóa khoảng trắng thừa
# Chuyển thành chữ in hoa
# Không cho phép tên rỗng

# Phân biệt Static Method và Class Method
# @staticmethod
# validate_account_number(account_number)
# Lý do:
# Hàm này chỉ kiểm tra dữ liệu đầu vào.
# Nó:
# Không cần truy cập self
# Không cần truy cập cls
# Nên dùng:
# @staticmethod
# @classmethod
# update_transaction_fee(cls, new_fee)
# Lý do:
# Hàm này thay đổi:
# transaction_fee
# là Class Attribute.
# Do đó cần truy cập class thông qua:
# cls.transaction_fee
# nên phải dùng:
# @classmethod

# (2) Source Code Hoàn Chỉnh
from tabulate import tabulate

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = " ".join(new_name.strip().split())

        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            return

        self._account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total_cost = amount + BankAccount.transaction_fee

        if self.__balance < total_cost:
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch"
            )
            return False

        self.__balance -= total_cost
        return True

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        data = [
            ["Ngân hàng", BankAccount.bank_name],
            ["Số tài khoản", self.account_number],
            ["Tên chủ tài khoản", self.account_name],
            ["Số dư hiện tại", f"{self.balance:,} VND"],
            ["Phí giao dịch", f"{BankAccount.transaction_fee:,} VND"]
        ]
        print(tabulate(data, headers=["Thông tin", "Chi tiết"], tablefmt="fancy_grid"))

def create_account():
    """Chức năng 1: Mở tài khoản mới"""
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ")

        if BankAccount.validate_account_number(account_number):
            break

        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")

    account_name = input("Nhập tên chủ tài khoản: ")

    current_account = BankAccount(account_number, account_name)

    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Tên chủ tài khoản: {current_account.account_name}")

    return current_account

def view_account_info(current_account):
    """Chức năng 2: Xem thông tin tài khoản"""
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
    else:
        current_account.display_info()


def process_transaction(current_account):
    """Chức năng 3: Giao dịch Nạp / Rút tiền"""
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")

    transaction_choice = input("Chọn loại giao dịch (1-2): ")

    try:
        amount = int(input("Nhập số tiền giao dịch: "))
    except ValueError:
        print("Số tiền phải là số nguyên.")
        return

    if transaction_choice == "1":
        if current_account.deposit(amount):
            print(f"Nạp tiền thành công: +{amount:,} VND")
            print(f"Số dư mới: {current_account.balance:,} VND")

    elif transaction_choice == "2":
        if current_account.withdraw(amount):
            print(f"Rút tiền thành công: -{amount:,} VND")
            print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

        print(f"Số dư mới: {current_account.balance:,} VND")

    else:
        print("Lựa chọn không hợp lệ.")

def update_account_name(current_account):
    """Chức năng 4: Cập nhật Tên chủ tài khoản"""
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    old_name = current_account.account_name
    new_name = input("Nhập tên mới: ")
    current_account.account_name = new_name
    if current_account.account_name != old_name:
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

def update_transaction_fee_menu():
    """Chức năng 5: Đổi phí giao dịch hệ thống"""
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
            return
        BankAccount.update_transaction_fee(new_fee)
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
    except ValueError:
        print("Phí giao dịch phải là số nguyên.")

def main():
    current_account = None
    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ")
        if choice == "1":
            current_account = create_account()
        elif choice == "2":
            view_account_info(current_account)
        elif choice == "3":
            process_transaction(current_account)
        elif choice == "4":
            update_account_name(current_account)
        elif choice == "5":
            update_transaction_fee_menu()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()