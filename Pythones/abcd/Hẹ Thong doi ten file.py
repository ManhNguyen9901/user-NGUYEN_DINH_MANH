import os

def rename_files(directory_path):
    """
    Tự động đổi tên các file bài tập theo định dạng chuẩn.

    Args:
        directory_path (str): Đường dẫn đến thư mục chứa các file cần đổi tên.
    """
    # Các định dạng file cần xử lý
    file_extensions = ('.docx', '.pdf')
    
    # Lấy danh sách tất cả các file trong thư mục
    try:
        files = os.listdir(directory_path)
    except FileNotFoundError:
        print(f"Lỗi: Thư mục '{directory_path}' không tồn tại.")
        return

    # Duyệt qua từng file
    for filename in files:
        # Kiểm tra xem file có đúng định dạng cần xử lý không
        if filename.endswith(file_extensions):
            # Tách tên file và phần mở rộng
            base_name, extension = os.path.splitext(filename)
            
            # Tách các phần của tên file bằng dấu gạch dưới
            parts = base_name.split('_')
            
            # Kiểm tra xem tên file có đủ các phần cần thiết không
            if len(parts) >= 2:
                # Lấy mã sinh viên (phần đầu tiên)
                student_id = parts[0].strip()
                
                # Ghép lại tên sinh viên (có thể gồm nhiều từ)
                student_name = ' '.join(parts[1:]).strip()
                
                # Tạo tên file mới
                new_filename = f"{student_id}_{student_name}{extension}"
                
                # Nếu tên file mới khác tên file cũ, tiến hành đổi tên
                if filename != new_filename:
                    old_file_path = os.path.join(directory_path, filename)
                    new_file_path = os.path.join(directory_path, new_filename)
                    
                    try:
                        os.rename(old_file_path, new_file_path)
                        print(f"Đã đổi tên file: '{filename}' -> '{new_filename}'")
                    except OSError as e:
                        print(f"Lỗi khi đổi tên file '{filename}': {e}")
            else:
                print(f"Bỏ qua file '{filename}' vì không đúng định dạng.")
        else:
            print(f"Bỏ qua file '{filename}' vì không phải file .docx hoặc .pdf.")

# --- Cách sử dụng chương trình ---
# Bạn chỉ cần thay đổi đường dẫn bên dưới
# Ví dụ: nếu thư mục của bạn là 'D:\BaiTapNop', hãy thay đổi như sau:
# folder_path = 'D:\\BaiTapNop'

folder_path = 'duong_dan_den_thu_muc_cua_ban' # <--- THAY ĐỔI ĐƯỜNG DẪN Ở ĐÂY
rename_files(folder_path)