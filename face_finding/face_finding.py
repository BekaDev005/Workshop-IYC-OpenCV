import os
import time
import threading
import cv2
import numpy as np
import face_recognition
import streamlit as st
from PIL import Image

# --- НАСТРОЙКА СТРАНИЦЫ ---
st.set_page_config(
    page_title="CCTV Face Monitor",
    page_icon="📹",
    layout="wide",
    initial_sidebar_state="expanded",
)

SAVE_DIR = "alerts"
os.makedirs(SAVE_DIR, exist_ok=True)


# --- МНОГОПОТОЧНЫЙ ЗАХВАТ ВИДЕО (RTSP / WEBCAM) ---
class VideoStream:
    def __init__(self, src):
        self.src = src
        self.cap = cv2.VideoCapture(self.src)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        self.ret, self.frame = self.cap.read()
        self.stopped = False
        self.lock = threading.Lock()

    def start(self):
        thread = threading.Thread(target=self.update, daemon=True)
        thread.start()
        return self

    def update(self):
        while not self.stopped:
            if not self.cap.isOpened():
                time.sleep(2)
                self.cap = cv2.VideoCapture(self.src)
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                continue

            ret, frame = self.cap.read()
            if not ret:
                self.cap.release()
                continue

            with self.lock:
                self.ret = ret
                self.frame = frame

    def read(self):
        with self.lock:
            if self.frame is None:
                return False, None
            return self.ret, self.frame.copy()

    def stop(self):
        self.stopped = True
        self.cap.release()


# --- ПЕРЕВОД ДИСТАНЦИИ В ПРОЦЕНТЫ ---
def distance_to_confidence(face_distance, threshold=0.6):
    if face_distance > threshold:
        range_val = 1.0 - threshold
        linear_val = (1.0 - face_distance) / (range_val * 2.0)
        return max(0.0, linear_val * 100)
    else:
        range_val = threshold
        linear_val = 1.0 - (face_distance / (range_val * 2.0))
        return min(
            100.0,
            (linear_val + ((1.0 - linear_val) * np.power((linear_val - 0.5) * 2, 0.2))) * 100,
        )


# --- ЗАГРУЗКА И КОДИРОВАНИЕ НЕСКОЛЬКИХ ЭТАЛОНОВ ---
def encode_reference_images(uploaded_files):
    encodings = []
    valid_count = 0
    for uploaded_file in uploaded_files:
        image = Image.open(uploaded_file).convert("RGB")
        img_np = np.array(image)
        face_encs = face_recognition.face_encodings(img_np)
        if face_encs:
            encodings.append(face_encs[0])
            valid_count += 1
    return encodings, valid_count


# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ---
if "running" not in st.session_state:
    st.session_state.running = False
if "alerts" not in st.session_state:
    st.session_state.alerts = []


# --- БОКОВАЯ ПАНЕЛЬ УПРАВЛЕНИЯ ---
with st.sidebar:
    st.header("⚙️ Настройки системы")

    # 1. Загрузка нескольких эталонных фото
    st.subheader("1. Эталонные фото (3–5 шт.)")
    uploaded_refs = st.file_uploader(
        "Загрузите снимки (анфас, в профиль, в очках и без)",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )

    # 2. Источник видео
    st.subheader("2. Источник видео")
    source_type = st.radio("Тип камеры", ["Веб-камера (0)", "IP-камера (RTSP)"])
    if source_type == "Веб-камера (0)":
        video_source = 0
    else:
        video_source = st.text_input(
            "RTSP URL",
            value="rtsp://admin:password@192.168.1.100:554/stream1",
        )

    # 3. Параметры распознавания
    st.subheader("3. Параметры детекции")
    similarity_threshold = st.slider(
        "Порог совпадения (%)",
        min_value=50,
        max_value=95,
        value=75,
        step=1,
        help="Для видеонаблюдения рекомендуется 75–80%.",
    )
    confirm_frames = st.number_input(
        "Кадров подряд для подтверждения",
        min_value=1,
        max_value=10,
        value=2,
    )
    alert_cooldown = st.number_input(
        "Пауза между уведомлениями (сек)",
        min_value=3,
        max_value=120,
        value=15,
    )
    process_every_n = st.slider(
        "Обрабатывать каждый N-й кадр",
        min_value=1,
        max_value=10,
        value=4,
    )

    # 4. Зона интереса (ROI)
    st.subheader("4. Зона интереса (ROI)")
    use_roi = st.checkbox(
        "Включить поиск только в выбранной области",
        value=False,
        help="Обрезает кадр перед распознаванием: снижает нагрузку на CPU и убирает ложные срабатывания.",
    )
    if use_roi:
        roi_x1, roi_x2 = st.slider("По горизонтали (X, %)", 0, 100, (20, 80))
        roi_y1, roi_y2 = st.slider("По вертикали (Y, %)", 0, 100, (15, 85))
    else:
        roi_x1, roi_x2, roi_y1, roi_y2 = 0, 100, 0, 100

    st.divider()
    col_start, col_stop = st.columns(2)
    with col_start:
        start_btn = st.button("▶️ Старт", use_container_width=True, type="primary")
    with col_stop:
        stop_btn = st.button("⏹️ Стоп", use_container_width=True)

    if start_btn:
        st.session_state.running = True
    if stop_btn:
        st.session_state.running = False


# --- ОСНОВНАЯ ОБЛАСТЬ ---
st.title("📹 Панель контроля распознавания лиц")

col_video, col_log = st.columns([2.2, 1])

with col_video:
    status_placeholder = st.empty()
    video_placeholder = st.empty()

with col_log:
    st.subheader("🔔 Последние срабатывания")
    log_placeholder = st.empty()


def render_alerts():
    with log_placeholder.container():
        if not st.session_state.alerts:
            st.info("Совпадений пока нет.")
            return
        for item in reversed(st.session_state.alerts[-5:]):
            st.markdown(f"**{item['time']}** — сходство: `{item['conf']:.1f}%`")
            if os.path.exists(item["path"]):
                st.image(item["path"], use_container_width=True)
            st.divider()


render_alerts()

# --- ЗАПУСК МОНИТОРИНГА ---
if st.session_state.running:
    if not uploaded_refs:
        status_placeholder.error("Сначала загрузите хотя бы одно эталонное фото в боковой панели.")
        st.session_state.running = False
    else:
        with st.spinner("Анализ эталонных фотографий..."):
            ref_encodings, valid_count = encode_reference_images(uploaded_refs)

        if valid_count == 0:
            status_placeholder.error("Ни на одном из загруженных фото не удалось найти лицо.")
            st.session_state.running = False
        else:
            status_placeholder.success(
                f"Загружено эталонных лиц: **{valid_count}** из {len(uploaded_refs)}. Идёт мониторинг..."
            )

            stream = VideoStream(video_source).start()
            time.sleep(0.8)

            frame_count = 0
            consecutive_hits = 0
            last_alert_time = 0
            last_boxes = []  # Сохраняем последние рамки для плавной отрисовки

            try:
                while st.session_state.running:
                    ret, frame = stream.read()
                    if not ret or frame is None:
                        status_placeholder.warning("Ожидание сигнала с камеры...")
                        time.sleep(0.2)
                        continue

                    h, w = frame.shape[:2]
                    frame_count += 1

                    # Вычисляем координаты зоны интереса (ROI)
                    x1 = int(w * (roi_x1 / 100.0))
                    x2 = int(w * (roi_x2 / 100.0))
                    y1 = int(h * (roi_y1 / 100.0))
                    y2 = int(h * (roi_y2 / 100.0))

                    # Гарантируем корректные границы при узком слайдере
                    if x2 - x1 < 20 or y2 - y1 < 20:
                        x1, y1, x2, y2 = 0, 0, w, h

                    if frame_count % process_every_n == 0:
                        # Обрезаем кадр по ROI (или берем целиком, если ROI выключен)
                        roi_frame = frame[y1:y2, x1:x2] if use_roi else frame
                        offset_x = x1 if use_roi else 0
                        offset_y = y1 if use_roi else 0

                        # Уменьшаем в 2 раза для ускорения работы на CPU
                        small_frame = cv2.resize(roi_frame, (0, 0), fx=0.5, fy=0.5)
                        rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

                        face_locations = face_recognition.face_locations(rgb_small)
                        face_encodings = face_recognition.face_encodings(rgb_small, face_locations)

                        found_in_frame = False
                        best_conf = 0.0
                        last_boxes = []

                        for (top, right, bottom, left), face_enc in zip(face_locations, face_encodings):
                            # Сравниваем со ВСЕМИ эталонами и берем минимальное расстояние
                            distances = face_recognition.face_distance(ref_encodings, face_enc)
                            min_distance = np.min(distances)
                            confidence = distance_to_confidence(min_distance)

                            # Переводим координаты обратно в масштаб полного кадра с учетом ROI
                            abs_top = top * 2 + offset_y
                            abs_right = right * 2 + offset_x
                            abs_bottom = bottom * 2 + offset_y
                            abs_left = left * 2 + offset_x

                            if confidence >= similarity_threshold:
                                found_in_frame = True
                                best_conf = max(best_conf, confidence)
                                color = (0, 255, 0)
                                label = f"MATCH {confidence:.1f}%"
                            else:
                                color = (0, 0, 255)
                                label = f"Unknown {confidence:.1f}%"

                            last_boxes.append((abs_left, abs_top, abs_right, abs_bottom, color, label))

                        # Подтверждение по нескольким кадрам подряд
                        if found_in_frame:
                            consecutive_hits += 1
                        else:
                            consecutive_hits = 0

                        # Срабатывание уведомления
                        if consecutive_hits >= confirm_frames:
                            now = time.time()
                            if now - last_alert_time > alert_cooldown:
                                ts = time.strftime("%Y-%m-%d_%H-%M-%S")
                                img_path = os.path.join(SAVE_DIR, f"found_{ts}.jpg")

                                # Рисуем рамки перед сохранением
                                alert_frame = frame.copy()
                                for (l, t, r, b, c, lbl) in last_boxes:
                                    cv2.rectangle(alert_frame, (l, t), (r, b), c, 2)
                                    cv2.putText(
                                        alert_frame, lbl, (l, max(t - 10, 20)),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, c, 2,
                                    )
                                cv2.imwrite(img_path, alert_frame)

                                st.session_state.alerts.append({
                                    "time": time.strftime("%H:%M:%S"),
                                    "conf": best_conf,
                                    "path": img_path,
                                })
                                render_alerts()
                                last_alert_time = now
                                consecutive_hits = 0

                    # Отрисовка ROI-зоны, если включена
                    display_frame = frame.copy()
                    if use_roi:
                        cv2.rectangle(display_frame, (x1, y1), (x2, y2), (255, 180, 0), 2)
                        cv2.putText(
                            display_frame, "ROI ACTIVE", (x1 + 8, max(y1 + 25, 25)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 180, 0), 2,
                        )

                    # Отрисовка последних найденных рамок лиц
                    for (l, t, r, b, c, lbl) in last_boxes:
                        cv2.rectangle(display_frame, (l, t), (r, b), c, 2)
                        cv2.putText(
                            display_frame, lbl, (l, max(t - 10, 20)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, c, 2,
                        )

                    rgb_display = cv2.cvtColor(display_frame, cv2.COLOR_BGR2RGB)
                    video_placeholder.image(rgb_display, channels="RGB", use_container_width=True)

            finally:
                stream.stop()
else:
    status_placeholder.info("Загрузите эталонные фото в боковой панели и нажмите **«▶️ Старт»**.")