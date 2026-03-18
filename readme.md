图片本身是字节流。
字节流通过cv2.imread加载后，变成了numpy array。
如果纯加载字节流，可以使用python的open。

在http发送中，数据必须通过字节流传输，所以无法直接传输numpy array。
所以numpy array必须encode回字节流才能传输。

同样，接受时，server端接收的是字节流，必须通过decode才能回到numpy array格式。
无论你用哪种方式从客户端发送图像 ——
    方式 A：客户端是 .jpg 文件 → 用 open(..., 'rb') 读 bytes → multipart 上传
    方式 B：客户端是 numpy array → 用 cv2.imencode() 转成 bytes → multipart 上传




在返回端，建议使用npz，虽然并非效率最高，但是最方便。
