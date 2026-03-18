from flask import Flask, request, Response
import numpy as np
import requests
import cv2
import io

app = Flask(__name__)

# === server.py for multi picures===
@app.route('/', methods=['POST'])
def get_depth_batch():
    # 1. 获取所有上传的文件（关键：用 getlist）
    rgb_files = request.files.getlist('rgb')
    
    # NOTE:
    # when you are SURE that you only have one depth_gt file, 
    # you can use get() instead of getlist() 
    # it is recommended to use getlist() for consistency, 
    # even if you expect only one file, 
    # to avoid potential issues with multiple files
    
    # rgb_files = request.files.get['rgb']  # this  equals to request.files.getlist('rgb')[0]

    depth_gt_files = request.files.getlist('depth_gt')  # 可选，按需使用
    
    conf_threshold = float(request.form.get('conf_threshold', 2.0))

    # 2. 读取所有 RGB 图像为 numpy arrays
    rgb_images = []
    for f in rgb_files:
        img_bytes = f.read()
        img_array = np.frombuffer(img_bytes, np.uint8)
        image = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        rgb_images.append(image)
    

    # do something


    # return the results

    # NOTE, you can only send a dict
    # you can not send a list of dicts!
    buffer = io.BytesIO()
    np.savez_compressed(
        buffer,
        x=0,
        y=0,
        # ...
    )
    buffer.seek(0)

    return Response(
        buffer.getvalue(),
        mimetype='application/octet-stream',
        headers={
            'Content-Disposition': 'attachment; filename="prediction.npz"'
        }
    )

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)