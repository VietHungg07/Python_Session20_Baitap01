# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths
def process_player_stats(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats_list:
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
# Chạy hệ thống
process_player_stats(data)