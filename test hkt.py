current_playlist = []

while True:
    print("\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
    print("1. Thêm bài hát mới & Phân tích dữ liệu")
    print("2. Quản lý danh sách phát")
    print("3. Tìm kiếm và thay thế tên bài hát")
    print("4. Sắp xếp danh sách phát")
    print("5. Thoát chương trình")
    print("=======================================================")
    
    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case '1':
            print("\n--- THÊM BÀI HÁT MỚI ---")
            song_title = input("Nhập tên bài hát: ").strip()
            artist_name = input("Nhập tên nghệ sĩ: ").strip()
            
            if not song_title or not artist_name:
                print("Tên bài hát và Nghệ sĩ không được để trống.")
                continue
                
            genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            
            song_title = song_title.title()
            artist_name = artist_name.upper()
            
            genre_list = []
            for g in genres_string.split(','):
                if g.strip():
                    genre_list.append(g.strip())
            
            print(f"\nThông tin bài hát sau khi chuẩn hóa:")
            print(f"Tên bài hát: {song_title}")
            print(f"Nghệ sĩ: {artist_name}")
            print(f"Danh sách thể loại: {genre_list}")
            print(f"Số lượng thể loại: {len(genre_list)}")
            
            song_full = f"{song_title} - {artist_name}"
            current_playlist.append(song_full)
            print(f"\nĐã thêm bài hát vào Playlist: {song_full}")

        case '2':
            sub_choice = input("Chọn chức năng con (1-5): ")
            
            match sub_choice:
                case '1':
                    idx_str = input("Nhập vị trí index muốn chèn: ")
                    if idx_str.isdigit():
                        idx = int(idx_str)
                        t = input("Tên bài hát: ").strip().title()
                        a = input("Tên nghệ sĩ: ").strip().upper()
                        if 0 <= idx < len(current_playlist):
                            current_playlist.insert(idx, f"{t} - {a}")
                            print(f"Đã chèn vào index {idx}: {t} - {a}")
                        else:
                            print("Vị trí không hợp lệ, thêm vào cuối.")
                            current_playlist.append(f"{t} - {a}")
                    else: print("Lựa chọn phải là số nguyên.")
                case '2':
                    name_del = input("Nhập chính xác tên bài hát cần xóa: ")
                    if name_del in current_playlist:
                        current_playlist.remove(name_del)
                        print(f"Đã xóa: {name_del}")
                    else: print("Bài hát không tồn tại.")
                case '3':
                    if current_playlist:
                        print(f"Đã xóa: {current_playlist.pop()}")
                    else: print("Playlist hiện đang trống!")
                case '4':
                    for i, s in enumerate(current_playlist, 1):
                        print(f"{i}. {s}")
                    print(f"Tổng số bài hát: {len(current_playlist)}")

        case '3':
            if not current_playlist:
                print("Playlist hiện đang trống!")
                continue
            search_key = input("Nhập từ khóa cần tìm: ")
            replace_key = input("Nhập từ khóa thay thế: ")
            count = 0
            for i in range(len(current_playlist)):
                if search_key.lower() in current_playlist[i].lower():
                    current_playlist[i] = current_playlist[i].replace(search_key, replace_key)
                    count += 1
            if count > 0:
                print(f"Tổng số lần thay thế: {count}")
            else:
                print("Không tìm thấy bài hát nào chứa từ khóa này.")

        case '4':
            if not current_playlist:
                print("Playlist hiện đang trống!")
                continue
            sub = input("1. Sắp xếp A-Z | 2. Đảo ngược: ")
            if sub == '1':
                current_playlist.sort()
                print("Đã sắp xếp A-Z.")
            elif sub == '2':
                current_playlist.reverse()
                print("Đã đảo ngược danh sách.")
        
        case '5':
            print("Dữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại.")

#
#    - Hệ thống khởi tạo danh sách 'current_playlist' rỗng.
#    - Vòng lặp 'while True' giữ chương trình luôn hoạt động.
#    - Sử dụng 'match-case' để phân luồng người dùng vào các chức năng (thêm, xóa, tìm kiếm, sắp xếp).
#    - Mỗi lựa chọn đều kiểm tra tính hợp lệ trước khi thực hiện hành động.
#    - Bẫy 1 (Rỗng): Sử dụng 'if not song_title' để chặn nhập dữ liệu trống.
#    - Bẫy 2 (Index lỗi): Kiểm tra '0 <= idx < len(list)' trước khi chèn, nếu sai sẽ mặc định append vào cuối.
#    - Bẫy 3 (Xóa sai): Dùng 'if name in list' trước khi .remove() để tránh lỗi ValueError.
#    - Bẫy 4 (Playlist rỗng): Kiểm tra 'if not current_playlist' cho các chức năng 3 và 4.
#    - Bẫy 5 (Kiểu dữ liệu): Sử dụng '.isdigit()' để kiểm tra số nguyên trước khi ép kiểu int().
#    - Xử lý chuỗi: .strip() (xóa khoảng trắng), .title() (viết hoa chữ cái đầu), .upper() (viết hoa toàn bộ), .replace() (thay thế).
#    - Thao tác danh sách: .append() (thêm cuối), .insert() (chèn vị trí), .remove() (xóa theo giá trị), .pop() (xóa cuối), .sort() (sắp xếp), .reverse() (đảo ngược).
#    - Duyệt danh sách: Sử dụng 'for i in range(len())' để tìm và thay thế, sử dụng 'enumerate()' để đánh số thứ tự khi in.
