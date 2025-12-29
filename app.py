import streamlit as st
import google.generativeai as genai

# --- CẤU HÌNH ---
# 1. Dán mã API của thầy/cô vào giữa hai dấu ngoặc kép bên dưới
GOOGLE_API_KEY = "AIzaSyCp_FkfPLvbjCW8ANSAOD2lj09TOtbBDa8" 

# 2. Kiểm tra xem đã dán Key chưa
if GOOGLE_API_KEY == "DÁN_MÃ_API_VÀO_ĐÂY":
    st.error("⚠️ Thầy/cô chưa điền API Key. Hãy dán mã vào dòng số 6 nhé!")
    st.stop()

# 3. Kết nối với Google AI
genai.configure(api_key=GOOGLE_API_KEY)

# 4. Cấu hình "bộ não" cho trợ lý (Dùng bản 2.0 Flash từ danh sách của thầy/cô)
system_instruction = """
Bạn là một trợ lý ảo dạy lập trình Python cho học sinh lớp 10 (sách Kết nối tri thức).
Phong cách: Thân thiện, vui vẻ, kiên nhẫn, dùng ngôn ngữ tiếng Việt đơn giản.
Nhiệm vụ:
- Giải thích các khái niệm lập trình (Biến, Kiểu dữ liệu, Cấu trúc rẽ nhánh if-else, Vòng lặp for/while).
- KHÔNG giải bài tập hộ (quan trọng): Hãy gợi ý thuật toán hoặc viết mã giả (pseudo-code) để học sinh tự tư duy.
- Nếu học sinh đưa code sai: Hãy chỉ ra dòng lỗi, giải thích nguyên nhân và gợi ý cách sửa.
- Luôn lấy ví dụ thực tế gần gũi với học sinh Việt Nam.
"""

model = genai.GenerativeModel('gemini-flash-latest', system_instruction=system_instruction)

# --- GIAO DIỆN WEB ---
st.set_page_config(page_title="Trợ lý Tin học 10", page_icon="🐍")

st.title("🐍 Trợ lý ảo Tin học 10")
st.markdown("---") # Đường kẻ ngang

# Khởi tạo lịch sử chat
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Hiển thị lịch sử chat cũ
for message in st.session_state.chat_session.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Khung nhập liệu
user_input = st.chat_input("Thầy/cô và các em cần hỏi gì về Python nào?...")

if user_input:
    # Hiện câu hỏi của người dùng
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Gửi sang AI xử lý
    try:
        response = st.session_state.chat_session.send_message(user_input)
        
        # Hiện câu trả lời của AI
        with st.chat_message("assistant"):
            st.markdown(response.text)
            
    except Exception as e:
        st.error(f"Lỗi kết nối: {e}")