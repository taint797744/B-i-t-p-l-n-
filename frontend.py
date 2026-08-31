import streamlit as st

st.set_page_config(page_title="Hệ thống Cuộc thi Nhiếp Ảnh", page_icon="🎞️", layout="centered")

st.title("🎞️ Chào mừng đến với Film Contest Platform")
st.markdown("""
Hệ thống được chia thành 3 cổng thông tin độc lập. 
**Vui lòng chọn cổng đăng nhập của bạn ở Menu bên trái (Sidebar):**

* **👤 Participant Portal:** Dành cho thí sinh nộp tác phẩm và quản lý cuộn phim.
* **⚖️ Judge Portal:** Dành cho Ban giám khảo xem và chấm điểm bài thi.
* **🛠️ Admin Portal:** Dành cho Ban tổ chức và Quản trị viên kiểm soát hệ thống.
""")