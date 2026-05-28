# Nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Mỗi chi nhánh có cố định 2 lớp học
class_count = 2

# Duyệt qua từng chi nhánh
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")

    # Duyệt qua từng lớp trong chi nhánh
    for classroom in range(1, class_count + 1):

        # Lặp cho đến khi nhập được số học viên hợp lệ
        while True:
            student_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))

            # Edge case 1: số học viên âm
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            # Edge case 2: lớp vắng toàn bộ
            if student_count == 0:
                print(
                    f"Chi nhánh {branch} - Lớp {classroom}: "
                    "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
                )
                break

            # Trường hợp lớp học ổn định
            if student_count >= 20:
                print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
                break

            # Trường hợp lớp cần theo dõi
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")
            break