import os
import random
from docx import Document # Cần cài đặt thư viện python-docx

# Bạn cần cài đặt thư viện python-docx nếu chưa có
# Mở Command Prompt hoặc Terminal và chạy lệnh sau:
# pip install python-docx

def create_dummy_files(directory_path, num_files=300):
    """
    Tạo các file .docx và .pdf giả để kiểm tra chương trình.

    Args:
        directory_path (str): Đường dẫn đến thư mục sẽ tạo file.
        num_files (int): Số lượng file muốn tạo.
    """
    # Danh sách họ và tên đệm/tên chính để tạo tên ngẫu nhiên
    first_names = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan"]
    middle_names = ["Thị", "Văn", "Công", "Minh", "Hữu", "Đức"]
    last_names = ["Anh", "Bình", "Chương", "Dung", "Giang", "Hà", "Hải", "Lan", "Nam", "Phúc"]

    # Đảm bảo thư mục tồn tại
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)
        print(f"Đã tạo thư mục: {directory_path}")

    for i in range(num_files):
        # Tạo mã sinh viên ngẫu nhiên (8 chữ số)
        student_id = ''.join(random.choices('0123456789', k=8))
        
        # Tạo tên sinh viên ngẫu nhiên
        student_name = f"{random.choice(first_names)} {random.choice(middle_names)} {random.choice(last_names)}"
        
        # Tạo tên bài tập ngẫu nhiên
        exercise_number = random.randint(1, 10)
        
        # Chọn đuôi file ngẫu nhiên (.docx hoặc .pdf)
        file_extension = random.choice(['.docx', '.pdf'])
        
        # Tạo tên file không chuẩn
        filename = f"{student_id}_{student_name}_Bai tap {exercise_number}_v{random.randint(1, 2)}{file_extension}"
        
        file_path = os.path.join(directory_path, filename)
        
        # Tạo file trống (hoặc có nội dung đơn giản)
        try:
            if file_extension == '.docx':
                # Sử dụng thư viện python-docx để tạo file .docx
                document = Document()
                document.add_heading('Đây là file bài tập giả', 0)
                document.save(file_path)
            elif file_extension == '.pdf':
                # Đối với .pdf, ta chỉ tạo một file trống đơn giản
                with open(file_path, 'w') as f:
                    f.write("Đây là file bài tập giả.")
            
            print(f"Đã tạo file {i+1}/{num_files}: {filename}")
        except Exception as e:
            print(f"Lỗi khi tạo file '{filename}': {e}")
            
# --- Cách sử dụng chương trình ---
# Đường dẫn đến thư mục bạn muốn tạo file
# Ví dụ: 'D:\\TestRename'
# Lưu ý: Thay đổi đường dẫn này theo ý muốn của bạn
test_folder = 'TestRename' # <--- THAY ĐỔI ĐƯỜNG DẪN Ở ĐÂY
create_dummy_files(test_folder)