total_points = 100
def add_reward_points(points_earned, points):
    points = points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return points

total_points = add_reward_points(50, total_points)
print("Tổng điểm hiện tại của khách hàng:", total_points)

# Python đọc tới total_points trong hàm thì mặc định là local
# Cách sửa 1: Từ khóa global nào trong Python giúp chúng ta khai báo 
# bên trong hàm rằng: "Hãy sử dụng và thay đổi biến toàn cục ở bên ngoài, đừng tạo biến cục bộ mới"
# Cách sửa 2 (Clean code hơn - Ưu tiên): Thay vì can thiệp trực tiếp vào biến toàn cục, một hàm tốt (pure function) 
# nên nhận tham số đầu vào (tổng điểm cũ, điểm mới) và dùng lệnh return để trả về tổng điểm đã cộng
# Hãy sửa lại theo Cách 2 (sử dụng tham số và trả về giá trị thay vì dùng biến toàn cục bên trong hàm) để code rõ ràng và ít lỗi ngầm hơn.