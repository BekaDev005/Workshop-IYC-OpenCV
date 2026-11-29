import cv2 
import mediapipe as mp 
import urllib.request
import os

# 1. Загрузка нейросети (Tasks API требует отдельного файла модели)
model_path = 'hand_landmarker.task'
if not os.path.exists(model_path):
    print("Первый запуск: скачиваем файл нейросети MediaPipe (около 3 МБ)...")
    url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
    urllib.request.urlretrieve(url, model_path)
    print("Модель успешно скачана!")

# 2. Настройка нового MediaPipe Tasks API
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2, # Ищем максимум 2 руки
    min_hand_detection_confidence=0.7,
    min_hand_presence_confidence=0.7,
    min_tracking_confidence=0.7
)

# Индексы кончиков пальцев
tip_ids = [4, 8, 12, 16, 20]

# Связи между точками для ручной отрисовки "скелета" руки
HAND_CONNECTIONS = [
    (0,1), (1,2), (2,3), (3,4),
    (0,5), (5,6), (6,7), (7,8),
    (5,9), (9,10), (10,11), (11,12),
    (9,13), (13,14), (14,15), (15,16),
    (13,17), (17,18), (18,19), (19,20),
    (0,17)
]

# 3. Запуск распознавания и камеры
with HandLandmarker.create_from_options(options) as landmarker:
    cap = cv2.VideoCapture(0)
    timestamp_ms = 0 # Искусственный таймер времени для видео
    
    while True:
        success, img = cap.read()
        if not success:
            print("Не удалось получить кадр с камеры")
            break
            
        img = cv2.flip(img, 1) # Зеркалим изображение
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Конвертируем изображение для MediaPipe
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        timestamp_ms += 33 # Имитация 30 кадров в секунду
        
        # Ищем руки
        result = landmarker.detect_for_video(mp_image, timestamp_ms)
        
        total_fingers = 0
        
        # Если руки найдены
        if result.hand_landmarks:
            for i in range(len(result.hand_landmarks)):
                hand_landmarks = result.hand_landmarks[i]
                hand_info = result.handedness[i][0]
                
                h, w, _ = img.shape
                lm_list = []
                
                # Извлекаем координаты и рисуем суставы
                for idx, lm in enumerate(hand_landmarks):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([idx, cx, cy])
                    cv2.circle(img, (cx, cy), 5, (0, 0, 255), cv2.FILLED)
                    
                # Рисуем зеленые линии скелета между суставами
                for connection in HAND_CONNECTIONS:
                    start_idx, end_idx = connection
                    cv2.line(img, 
                             (lm_list[start_idx][1], lm_list[start_idx][2]), 
                             (lm_list[end_idx][1], lm_list[end_idx][2]), 
                             (0, 255, 0), 2)
                
                # Считаем пальцы
                if len(lm_list) == 21:
                    fingers = []
                    hand_type = hand_info.category_name # "Left" или "Right"
                    
                    # Проверка большого пальца
                    if hand_type == "Right":
                        if lm_list[tip_ids[0]][1] < lm_list[tip_ids[0] - 1][1]:
                            fingers.append(1)
                        else:
                            fingers.append(0)
                    else: # Left
                        if lm_list[tip_ids[0]][1] > lm_list[tip_ids[0] - 1][1]:
                            fingers.append(1)
                        else:
                            fingers.append(0)
                            
                    # Проверка остальных 4 пальцев
                    for id in range(1, 5):
                        if lm_list[tip_ids[id]][2] < lm_list[tip_ids[id] - 2][2]:
                            fingers.append(1)
                        else:
                            fingers.append(0)
                            
                    # Прибавляем поднятые пальцы текущей руки к общему счету
                    total_fingers += fingers.count(1)
                    
        # Выводим финальную цифру
        cv2.putText(img, f'Fingers: {total_fingers}', (30, 80), 
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)
        
        cv2.imshow("Hand Tracker", img)
        
        # Выход по нажатию клавиши 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()

