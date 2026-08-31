import streamlit as st
import requests

# Cấu hình API Backend của bạn (Flask đang chạy ở cổng 9999)
API_URL = "http://127.0.0.1:9999/api/submissions"

# Cài đặt tiêu đề trang web
st.set_page_config(page_title="Nộp Tác Phẩm Nhiếp Ảnh", page_icon="📷")

st.title("📷 Nộp Tác Phẩm Nhiếp Ảnh Phim")
st.markdown("Điền thông tin cuộn phim và thiết bị để tham gia cuộc thi.")

# Tạo Form nhập liệu
with st.form("submission_form"):
    title = st.text_input("Tiêu đề tác phẩm (*)", placeholder="Ví dụ: Hà Nội mùa thu")
    image_url = st.text_input("Đường dẫn ảnh (Image URL) (*)", placeholder="https://...")
    
    col1, col2 = st.columns(2)
    with col1:
        film_stock = st.text_input("Loại phim (Film Stock) (*)", placeholder="Ví dụ: Kodak Gold 200")
    with col2:
        film_format = st.selectbox("Định dạng phim", ["35mm", "120mm", "4x5"])
        
    col3, col4, col5 = st.columns(3)
    with col3:
        camera = st.text_input("Máy ảnh (Camera) (*)", placeholder="Ví dụ: Canon AE-1")
    with col4:
        lens = st.text_input("Ống kính (Lens)", placeholder="Ví dụ: 50mm f/1.4")
    with col5:
        iso = st.number_input("ISO", min_value=1, max_value=6400, value=200, step=1)
        
    col6, col7 = st.columns(2)
    with col6:
        developing_lab = st.text_input("Phòng tráng phim (Lab)", placeholder="Ví dụ: Nadir Lab")
    with col7:
        scanning_specs = st.text_input("Thông số Scanner", placeholder="Ví dụ: Fuji Frontier 3000")

    # Nút bấm submit form
    submitted = st.form_submit_button("🚀 Gửi bài dự thi")

    # Xử lý khi người dùng bấm nút
    if submitted:
        # Kiểm tra xem có bỏ trống các trường bắt buộc không
        if not title or not image_url or not film_stock or not camera:
            st.warning("⚠️ Vui lòng điền đầy đủ các trường có dấu (*).")
        else:
            # Gói dữ liệu lại để gửi cho Backend
            payload = {
                "title": title,
                "image_url": image_url,
                "film_stock": film_stock,
                "camera": camera,
                "lens": lens,
                "iso": iso,
                "film_format": film_format,
                "developing_lab": developing_lab,
                "scanning_specs": scanning_specs
            }
            
            try:
                # Hiển thị icon xoay vòng chờ đợi
                with st.spinner("Đang gửi dữ liệu lên Server..."):
                    # Gọi API POST sang Flask
                    response = requests.post(API_URL, json=payload)
                
                # Xử lý kết quả trả về
                if response.status_code in [200, 201]:
                    data = response.json()
                    st.success(f"✨ Nộp bài thành công! ID bài nộp của bạn là: {data.get('submission_id')}")
                    st.balloons() # Hiệu ứng bóng bay chúc mừng
                else:
                    st.error(f"❌ Lỗi từ server: {response.text}")
                    
            except Exception as e:
                st.error(f"❌ Không thể kết nối tới Backend. Hãy chắc chắn Flask Server đang chạy ở port 9999.\nChi tiết lỗi: {e}")