# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    """
    Tính chỉ số KDA theo công thức:
    KDA = (Kills + Assists) / Deaths
    """
    return (kills + assists) / deaths


def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name, kills, deaths, assists = player

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"{name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue


# Chạy chương trình
process_player_stats(player_stats)


""" 1. Giải thích lỗi ZeroDivisionError: division by zero
Lỗi này xảy ra vì tuyển thủ ShowMaker có số lần bị hạ gục (Deaths) bằng 0. Khi chương trình thực hiện phép tính KDA theo công thức (Kills + Assists) / Deaths, nó sẽ phải chia cho 0. Trong Python, phép chia cho 0 là không hợp lệ nên chương trình phát sinh lỗi ZeroDivisionError và bị dừng ngay lập tức.
2. Nếu xóa ShowMaker thì Chovy sẽ gặp lỗi gì? Vì sao?
Chương trình sẽ gặp lỗi ValueError. Nguyên nhân là dữ liệu Deaths của Chovy là chuỗi "ba" thay vì một số. Khi Python cố gắng chuyển "ba" sang kiểu số nguyên bằng hàm int(), việc chuyển đổi thất bại và phát sinh lỗi ValueError.
3. Đánh giá cách đặt tên biến theo chuẩn Clean Code
Các biến ds, x, n, k, d, a quá ngắn và không thể hiện rõ ý nghĩa, khiến người đọc khó hiểu chức năng của chương trình. Theo chuẩn Clean Code nên đổi thành:
ds → player_stats
x → player
n → name
k → kills
d → deaths
a → assists
Những tên này giúp code tự giải thích ý nghĩa của dữ liệu mà không cần chú thích thêm.
4. Lợi ích của việc tách hàm calculate_kda(kills, deaths, assists)

Việc tách công thức tính KDA thành một hàm riêng giúp tuân thủ nguyên tắc DRY (Don't Repeat Yourself), tránh lặp lại cùng một đoạn mã ở nhiều nơi. Ngoài ra, nó còn giúp code dễ đọc, dễ bảo trì, dễ kiểm thử và dễ sửa đổi khi công thức tính KDA thay đổi trong tương lai."""