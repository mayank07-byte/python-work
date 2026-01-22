import cv2
import os
from datetime import timedelta
import yt_dlp
from yolov9 import YOLOv9, draw_detections

os.makedirs("models", exist_ok=True)
model_path = "models/v9-m_mit.onnx"
detector = YOLOv9(model_path, conf_thres=0.3, device='cpu')

video_url = "https://www.youtube.com/watch?v=hmk5cxpAfcw"
start_time = timedelta(minutes=4, seconds=0)

with yt_dlp.YoutubeDL({'format': 'best'}) as ydl:
    info = ydl.extract_info(video_url, download=False)
    stream_url = info['url']

cap = cv2.VideoCapture(stream_url)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_FRAMES, int(fps * start_time.total_seconds()))

cv2.namedWindow("YOLOv9 Detection", cv2.WINDOW_NORMAL)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    class_ids, boxes, confidences = detector(frame)
    combined_img = draw_detections(frame, boxes, confidences, class_ids)

    # Count detected objects per frame
    obj_count = len(class_ids)
    cv2.putText(combined_img, f"Objects: {obj_count}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("YOLOv9 Detection", combined_img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
