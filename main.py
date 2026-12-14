"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, parse_user_id, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng (1-5): ").strip())
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            user_text = input("Mã người dùng: ")
            try:
                user = add_turn(turns, user_text)
                print(f"Đã ghi lượt của {user:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 2:
            print("1. Giải pháp 1  2. Giải pháp 2")
            try:
                solution = int(input("Chọn giải pháp: ").strip())
            except ValueError:
                print("Lựa chọn không hợp lệ.")
                continue

            if solution == 1:
                players = unique_v1(turns)
            elif solution == 2:
                players = unique_v2(turns)
            else:
                print("Lựa chọn không hợp lệ.")
                continue

            player_text = ", ".join(f"{user:06d}" for user in players[:10])
            print(f"{len(players)} người chơi: {player_text}")
        elif choice == 3:
            user_text = input("Mã người dùng: ")
            try:
                user = parse_user_id(user_text)
                total = count_turns(turns, user)
                print(f"{user:06d} đã lắc {total} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 4:
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, time_v1, time_v2 in benchmark(SIZES):
                print(f"{size} | {time_v1:.1f} | {time_v2:.1f}")
        elif choice == 5:
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
