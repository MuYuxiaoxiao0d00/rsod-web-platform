from fastapi import FastAPI, UploadFile, File
from fastapi.responses import Response
from ultralytics import YOLO
import cv2
import numpy as np
import io

# 创建FastAPI应用
app = FastAPI()

# 加载YOLO模型（和你之前test_cuda.py里的模型一致）
model = YOLO("yolo11n.pt")

@app.post("/api/detect/")
async def detect(file: UploadFile = File(...)):
    # 读取上传的图片
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # YOLO推理
    results = model(img)
    result_img = results[0].plot()  # 绘制检测结果

    # 把结果图片转为字节流
    _, img_encoded = cv2.imencode(".jpg", result_img)
    img_bytes = img_encoded.tobytes()

    # 返回图片给前端
    return Response(content=img_bytes, media_type="image/jpeg")