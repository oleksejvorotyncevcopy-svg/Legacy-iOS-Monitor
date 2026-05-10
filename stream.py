from flask import Flask, Response
from PIL import Image
import mss
import io
import time

app = Flask(__name__)

def generate_frames():
    with mss.MSS() as sct:
        monitor = sct.monitors[1]
        
        while True:
            start_time = time.time()
            sct_img = sct.grab(monitor)
            img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
            img = img.resize((1024, 768), Image.Resampling.BILINEAR)
            
            jpeg_io = io.BytesIO()
            img.save(jpeg_io, format="JPEG", quality=35) 
            jpeg_bytes = jpeg_io.getvalue()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n'
                   b'Content-Length: ' + f"{len(jpeg_bytes)}".encode() + b'\r\n'
                   b'Cache-Control: no-cache, no-store, must-revalidate\r\n\r\n' + 
                   jpeg_bytes + b'\r\n')
            
            elapsed = time.time() - start_time
            time.sleep(max(0, 0.06 - elapsed))

@app.route('/')
def index():
    return '''
    <html>
      <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        <meta name="apple-mobile-web-app-capable" content="yes">
        <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
        <title>Monitor</title>
      </head>
      <body style="margin:0; background:black; display:flex; justify-content:center; align-items:center; height:100vh; overflow:hidden;">
        <img src="/stream" style="width: 100%; height: 100%; object-fit: contain;" />
      </body>
    </html>
    '''

@app.route('/stream')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
