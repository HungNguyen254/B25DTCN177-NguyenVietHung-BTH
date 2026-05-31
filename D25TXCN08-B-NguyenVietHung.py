player=[{

"ma_ct": "CR7",
"ten_ct": "Ronaldo",
"so_tran": 20,
"ban_thang": 15,
"kien_tao": 5,
"diem_thanh_tich": 0,
"danh_hieu": ""
}]
while True:
    print('Menu chức năng')
    print('1.Hiển thị danh sách cầu thủ')
    print('2.Thêm mới cầu thủ')
    print('3.Cập nhật thông tin cầu thủ')
    print('4.Xoá cầu thủ')
    print('5.Tìm kiếm cầu thủ')
    print('6.Sắp xếp danh sách cầu thủ')
    print('7.Thống kê cầu thủ theo danh hiệu')
    print('8.Thống kê số lượng cầu thủ theo danh hiệu.')
    print('9.Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất')
    print('10.Thoát')
    Choose = input('Nhập lựa chọn của bạn: ')
    match Choose:
        case '1':
            print('Danh sách cầu thủ')
            for i,name in enumerate(player):
                print(f'{i + 1}. Mã cầu thủ:{name['ma_ct']} | Tên cầu thủ: {name['ten_ct']} | Số trận: {name['so_tran']} | Bàn thắng: {name['ban_thang']} | Kiến tạo: {name['kien_tao']} | Điểm thành tích: {name['diem_thanh_tich']} | Danh hiệu: {name['danh_hieu']}')
        case '2':
            New_player_id = input('Nhập mã cầu thủ mới').upper().strip()
            for i in player:
                if New_player_id == i['ma_ct']:
                    print('Mã cầu thủ không được trùng')
                    while New_player_id == i['ma_ct']:
                        New_player_id = input('Nhập mã cầu thủ mới').upper().strip()
            New_player_name  = input("Nhập tên cầu thủ: ").strip().title()
            New_player_game_play = int(input('Nhập số trận cầu thủ đã chơi: '))
            if New_player_game_play < 0:
                print('Dữ liệu không hợp lệ')
                continue
            New_player_goal = int(input('Nhập số bàn thắng của cầu thủ: '))
            if New_player_goal < 0:
                print('Dữ liệu không hợp lệ')
                continue
            New_player_construction = int(input('Số lượt kiến tạo của cầu thủ: '))
            if New_player_construction < 0:
                print('Dữ liệu không hợp lệ')
                continue
            New_player_achievement = (New_player_goal * 2) + New_player_construction
            if New_player_achievement > 40:
                New_player_title = 'Vàng'
            elif New_player_achievement > 20:
                New_player_title = 'Bạc'
            else:
                New_player_title = 'Đồng'
            player.append({
                'ma_ct':New_player_id,
                'ten_ct': New_player_name,
                'so_tran':New_player_game_play,
                'ban_thang': New_player_goal,
                'kien_tao': New_player_construction,
                'diem_thanh_tich':New_player_achievement,
                'danh_hieu': New_player_title
            }
            )
            print(f'Đã thêm cầu thủ có mã {New_player_id} thành công')
        case '3':
            print(player)
            Update_player = input('Nhập mã cầu thủ cần cập nhật: ').upper().strip()
            for i in player:
                if Update_player == i['ma_ct']:
                    Update_player_goal = int(input(f'Nhập bàn thắng mới của cầu thủ: '))
                    while Update_player_goal < 0:
                        print('Dữ liệu không hợp lệ,vui lòng nhập lại')
                        Update_player_goal = int(input(f'Nhập bàn thắng mới của cầu thủ: '))
                    Update_player_construction = int(input('Nhập bàn kiến tạo của cầu thủ: '))
                    while Update_player_construction < 0:
                        print('Dữ liệu không hợp lệ,vui lòng nhập lại')
                        Update_player_construction = int(input('Nhập bàn kiến tạo của cầu thủ: '))
                    Update_player_achievement = (Update_player_goal *2)+Update_player_construction
                    if Update_player_achievement > 40:
                        Update_player_title = 'Vàng'
                    elif Update_player_achievement > 20:
                        Update_player_title = 'Bạc'
                    else:
                        Update_player_title = 'Đồng'
                    i['ban_thang'] = Update_player_goal
                    i['kien_tao'] = Update_player_construction
                    i['diem_thanh_tich'] = Update_player_achievement
                    i['danh_hieu'] = Update_player_title
                    print('Đã cập nhật cầu thủ thành công')
        case '4':
            Delete_player = input('Nhập mã cầu thủ muốn xóa: ').upper().strip()
            for i in player:
                if Delete_player == i['ma_ct']:
                    confirm_delete = input('Bạn có chắc muốn xóa cầu thủ này(y/n):').upper().strip()
                    if confirm_delete == 'Y':
                        player.remove(i)
                    elif confirm_delete == 'N':
                        print('yêu cầu xóa đã bị hủy')
        case '5':
            Find_player_by_name = input('Nhập tên cầu thủ bạn cần tìm: ').strip().title()
            for i,name in enumerate(player):
                if Find_player_by_name == name['ten_ct'] or Find_player_by_name in name['ten_ct']:
                    print(f'{i + 1}. Mã cầu thủ:{name['ma_ct']} | Tên cầu thủ: {name['ten_ct']} | Số trận: {name['so_tran']} | Bàn thắng: {name['ban_thang']} | Kiến tạo: {name['kien_tao']} | Điểm thành tích: {name['diem_thanh_tich']} | Danh hiệu: {name['danh_hieu']}')
                else: 
                    print('Không tìm thấy cầu thủ')
        case '6':
 
            print('Danh sách cầu thủ sắp xếp theo điểm thành tích từ cao xuống thấp')
            print(player.sort(key=lambda x: x["diem_thanh_tich"], reverse=True))
        case '7':
            count_gold = 0
            count_silver = 0
            count_bronze = 0
            for i in player:
                if i['danh_hieu'] == 'Vàng':
                    count_gold += 1
                elif i['danh_hieu'] == 'Bạc':
                    count_silver += 1
                elif i['danh_hieu'] == 'Đồng':
                    count_bronze += 1
            print('Thống kê danh hiệu:')
            print('Cầu thủ có danh hiệu vàng',count_gold)
            print('Cầu thủ có danh hiệu bạc',count_silver)
            print('Cầu thủ có danh hiệu đồng',count_bronze)
        case '8':
            player_title_gold = []
            player_title_silver = []
            player_title_bronze = []
            for i in player:
                if i['danh_hieu'] == 'Vàng':
                    player_title_gold.append(i['ten_ct'])
                elif i['danh_hieu'] == 'Bạc':
                    player_title_silver.append(i['ten_ct'])
                elif i['danh_hieu'] == 'Đồng':
                    player_title_bronze.append(i['ten_ct'])
            print('Thống kê')
            print('các cầu thủ đạt danh hiệu vàng',player_title_gold)
            print('các cầu thủ đạt danh hiệu bạc',player_title_silver)
            print('các cầu thủ đạt danh hiệu đồng',player_title_bronze)
        case '9':
                max_score = max(ct["diem_thanh_tich"] for ct in player)
                min_score = min(ct["diem_thanh_tich"] for ct in player)
 
                max = [ct for ct in player if ct["diem_thanh_tich"] == max_score]
                min = [ct for ct in player if ct["diem_thanh_tich"] == min_score]
 
                print("\n--- Cầu thủ có điểm thành tích CAO NHẤT ---")
                for i,name in enumerate(max, 1):
                    print(f'{i + 1}. Mã cầu thủ:{name['ma_ct']} | Tên cầu thủ: {name['ten_ct']} | Số trận: {name['so_tran']} | Bàn thắng: {name['ban_thang']} | Kiến tạo: {name['kien_tao']} | Điểm thành tích: {name['diem_thanh_tich']} | Danh hiệu: {name['danh_hieu']}')
                   
 
                print("\n--- Cầu thủ có điểm thành tích THẤP NHẤT ---")
                for i,name in enumerate(min, 1):
                    print(f'{i + 1}. Mã cầu thủ:{name['ma_ct']} | Tên cầu thủ: {name['ten_ct']} | Số trận: {name['so_tran']} | Bàn thắng: {name['ban_thang']} | Kiến tạo: {name['kien_tao']} | Điểm thành tích: {name['diem_thanh_tich']} | Danh hiệu: {name['danh_hieu']}')
        case '10':
            break
        case _:
            print('Cú pháp không đúng')


                    
                





