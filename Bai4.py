# ======================================================
# HỆ THỐNG ĐÁNH GIÁ ĐIỂM DANH LỚP HỌC
# ======================================================

# ======================================================
# NHẬP SỐ LƯỢNG CHI NHÁNH
# ======================================================

branch_count = int(input("Nhập số lượng chi nhánh: "))

# ======================================================
# DUYỆT TỪNG CHI NHÁNH
# ======================================================

for branch_number in range(1, branch_count + 1):

    print(f"\n===== CHI NHÁNH {branch_number} =====")

    # ==================================================
    # MỖI CHI NHÁNH CÓ 2 LỚP
    # ==================================================

    for class_number in range(1, 3):

        # ==============================================
        # VALIDATION LOOP
        # ==============================================

        while True:

            attendance_count = int(input(
                f"Nhập số học viên đi học của lớp {class_number}: "
            ))

            # ==========================================
            # EDGE CASE: DỮ LIỆU ÂM
            # ==========================================

            if attendance_count < 0:

                print(
                    "Số học viên không hợp lệ. "
                    "Vui lòng nhập lại."
                )

            else:

                break

        # ==============================================
        # EDGE CASE: VẮNG TOÀN BỘ
        # ==============================================

        if attendance_count == 0:

            print(
                f"Chi nhánh {branch_number} - "
                f"Lớp {class_number}: "
                f"Lớp vắng toàn bộ. "
                f"Bỏ qua kiểm tra trạng thái."
            )

            continue

        # ==============================================
        # ĐÁNH GIÁ TRẠNG THÁI LỚP
        # ==============================================

        if attendance_count >= 20:

            print(
                f"Chi nhánh {branch_number} - "
                f"Lớp {class_number}: "
                f"Lớp học ổn định"
            )

        else:

            print(
                f"Chi nhánh {branch_number} - "
                f"Lớp {class_number}: "
                f"Lớp cần được nhắc nhở theo dõi"
            )