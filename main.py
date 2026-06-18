class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

    def calculate_revenue(self):
        total_revenue = self.price * self.quantity_sold - self.discount
        return total_revenue

    def classify_revenue(self):
        total_revenue = self.calculate_revenue()
        if total_revenue < 5000000:
            revenue_type = 'Thấp'
        elif total_revenue < 20000000:
            revenue_type = 'Trung bình'
        elif total_revenue < 50000000:
            revenue_type = 'Khá'
        else:
            revenue_type = 'Cao'
        return revenue_type


class ProductManager:
    def __init__(self):
        self.products = [
            Product('SP001', 'Laptop Dell', 15000000, 3, 2000000),
            Product('SP002', 'Chuột Logitech', 350000, 20, 500000),
            Product('SP003', 'Bàn phím cơ AKKO', 1200000, 10, 1000000),
            Product('SP004', 'Màn hình Samsung', 4500000, 5, 0),
            Product('SP005', 'Tai nghe Sony', 2500000, 1, 0)
        ]

    def show_all(self):
        if len(self.products) == 0:
            print("Danh sách sản phẩm hiện  VNDang rỗng!")
        else:
            print("=== DANH SÁCH SẢN PHẨM ===")
            for p in self.products:
                total_revenue = p.calculate_revenue()
                revenue_type = p.classify_revenue()
                print(f"Mã sp: {p.id} - Tên: {p.name} - Giá: {p.price:,} VND - Số lượng bán: {p.quantity_sold} - Giảm giá: {p.discount:,} VND - Tổng doanh thu: {total_revenue:,} VND - Loại doanh thu: {revenue_type}")

    def add_product(self):
        print("=== THÊM SẢN PHẨM MỚI === ")
        while True:
            duplicate = False
            id = input("Nhập mã sản phẩm: ").strip().upper()
            if id == "":
                print("Mã sản phẩm không được để trống")
                continue
            
            for p in self.products:
                if id == p.id:
                    print("Mã sản phẩm  VNDã tồn tại!")
                    duplicate = True
                    break
            if not duplicate:
                break

        while True:
            name = input("Nhập tên sản phẩm: ").strip()
            if name == "":
                print("Tên sản phẩm không được để trống")
            else:
                break

        while True:
            try:
                price = int(input("Nhập giá bán: "))
                if price < 0:
                    print("Giá bán phải lớn hơn bằng 0")
                else:
                    break
            except ValueError:
                print("Giá bán không hợp lệ!")

        while True:
            try:
                quantity_sold = int(input("Nhập số lượng  VNDã bán: "))
                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng  VNDã bán phải là số nguyên từ 0  VNDến 10,000")
                else:
                    break
            except ValueError:
                print("Số lượng  VNDã bán không hợp lệ!")

        while True:
            try:
                discount = int(input("Nhập Giảm giá: "))
                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                else:
                    break
            except ValueError:
                print("Giảm giá không hợp lệ!")

        new_product = Product(id, name, price, quantity_sold, discount)
        self.products.append(new_product)
        print("Thêm sản phẩm thành công!")
                                
    def update_product(self):
        print("=== CẬP NHẬT SẢN PHẨM ===")
        found = None
        while True:
            id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            if id == "":
                print("Mã sản phẩm không được để trống")
                continue
            
            for p in self.products:
                if id == p.id:
                    found = p
                    break
            
            if found is not None:
                break
            else:
                print("Không tìm thấy sản phẩm cần cập nhật!")
                return  

        while True:
            try:
                price = int(input("Nhập giá bán mới: "))
                if price < 0:
                    print("Giá bán phải lớn hơn bằng 0")
                else:
                    break
            except ValueError:
                print("Giá bán không hợp lệ!")

        while True:
            try:
                quantity_sold = int(input("Nhập số lượng  VNDã bán mới: "))
                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng  VNDã bán phải là số nguyên từ 0  VNDến 10,000")
                else:
                    break
            except ValueError:
                print("Số lượng  VNDã bán không hợp lệ!")

        while True:
            try:
                discount = int(input("Nhập Giảm giá mới: "))
                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                else:
                    break
            except ValueError:
                print("Giảm giá không hợp lệ!")

        found.price = price
        found.quantity_sold = quantity_sold
        found.discount = discount
        print("Cập nhật sản phẩm thành công!")
            
    def delete_product(self):
        print("=== XÓA SẢN PHẨM ===")
        found = None
        while True:
            id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            if id == "":
                print("Mã sản phẩm không được để trống")
                continue
            
            for p in self.products:
                if id == p.id:
                    found = p
                    break

            if found is not None:
                break
            else:
                print("Không tìm thấy sản phẩm cần xóa!")
                return  
        
        submit = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().upper()
        if submit == "N": 
            print("hủy thao tác")
            return
        elif submit == "Y":
            self.products.remove(found)
            print(f" Đã xóa sản phẩm {id} thành công!")
            
    def search_product(self):
        print("\n=== TÌM KIẾM SẢN PHẨM ===")
        found = False
        name = input("Nhập tên sản phẩm bạn muốn tìm kiếm: ").strip().lower()
        
        for p in self.products:
            if name in p.name.lower():
                found = True
                total_revenue = p.calculate_revenue()
                revenue_type = p.classify_revenue()
                print(f"Mã sp: {p.id} - Tên: {p.name} - Giá: {p.price:,} VND - Số lượng bán: {p.quantity_sold} - Giảm giá: {p.discount:,} VND - Tổng doanh thu: {total_revenue:,} VND - Loại doanh thu: {revenue_type}")
                return
            
        if not found:
            print(f"Không tìm thấy sản phẩm nào với từ khóa {name}")
    
    def statistics(self):
        if len(self.products) == 0:
            print("Chưa có dữ liệu để thống kê!")
            return
        
        low_count = 0
        mid_count = 0
        rather_count = 0
        high_count = 0
        total_revenue = 0

        for p in self.products:
            revenue_type = p.classify_revenue()
            if revenue_type == 'Thấp':
                low_count += 1
            elif revenue_type == 'Trung bình':
                mid_count += 1
            elif revenue_type == 'Khá':
                rather_count += 1
            elif revenue_type == 'Cao':
                high_count += 1

        print("=== PHÂN LOẠI DOANH THU ===")
        print(f"Số lượng sản phẩm doanh thu Thấp: {low_count}")
        print(f"Số lượng sản phẩm doanh thu Trung bình: {mid_count}")
        print(f"Số lượng sản phẩm doanh thu Khá: {rather_count}")
        print(f"Số lượng sản phẩm doanh thu Cao: {high_count}")
            
if __name__ == "__main__":
    manager = ProductManager()
    while True:
        print("================ MENU ================")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm mới")
        print("3. Cập nhật sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thống kê doanh thu")
        print("7. Thoát")
        print("=====================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()

        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_product()
        elif choice == "3":
            manager.update_product()
        elif choice == "4":
            manager.delete_product()
        elif choice == "5":
            manager.search_product()
        elif choice == "6":
            manager.statistics()
        elif choice == "7":
            print("Cảm ơn bạn Đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ vui lòng chọn lại!")