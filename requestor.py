from flask import Flask, request, Response
import numpy as np
import requests
import cv2
import io



# === requestor.py ===
def send_pics():
    # ==== example of sending multiple pics ====
    # 假设你有多个图片路径
    base_dir='imgs'
    rgb_paths = ['img1.jpg', 'img2.jpg', 'img3.jpg']
    depth_gt_paths = ['depth1.png', 'depth2.png', 'depth3.png']  # 如果要用

    # 构造 files 列表：注意每个文件都用相同的 key
    files = []
    for rgb_path in rgb_paths:
        files.append(('rgb', open(base_dir + '/' + rgb_path, 'rb')))
        # NOTE, the most compatible way 
        # for old server of sending the file should be
        # files.append(('rgb-n.jpg', (rgb_path, open(rgb_path, 'rb'), 'image/jpeg')))

    # for depth_path in depth_gt_paths:
    #     files.append(('depth_gt', open(depth_path, 'rb')))

    # ==== example of sending 1 picture ====
    # files = {
    #     'rgb': open('img1.jpg', 'rb'),
    #     'depth_gt': open('depth1.png', 'rb')
    # }
    
    # ===== if your original data is numpy array ======
    # you need to encode it to bytes
    # rgb_array = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    # _, rgb_encoded = cv2.imencode('.jpg', rgb_array)
    
    # ==== then send the encoded bytes as file ====
    # files = {
    #     'rgb': rgb_encoded,
    # }
    
    
    # 其他参数
    data = {'conf_threshold': '2.0'}

    # 发送 POST 请求
    resp = requests.post(
        'http://localhost:5000/',
        files=files,
        data=data
    )

    # 关闭文件句柄
    for _, f in files:
        f.close()
    
    # ====== 发送结束 ======



    # 服务器端返回npz格式
    data = np.load(io.BytesIO(resp.content))
    x=data['x']
    y=data['y']
    print(x)
    print(y)
    # ...

send_pics()