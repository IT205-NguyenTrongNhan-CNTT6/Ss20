# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

# Hàm tính KDA
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


# Hàm xử lý dữ liệu
def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name, kills, deaths, assists = player

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)
            print(f"{name}: KDA = {kda}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue


# Chạy chương trình
process_player_stats(player_stats)


# calculate_kda(): Hàm tính chỉ số KDA

# process_player_stats():
# - Duyệt danh sách tuyển thủ
# - Chuyển dữ liệu từ chuỗi sang số
# - Tính KDA
# - Bắt lỗi chia cho 0 (ZeroDivisionError)
# - Bắt lỗi dữ liệu không phải số (ValueError)
# - Dùng continue để chương trình tiếp tục xử lý tuyển thủ tiếp theo