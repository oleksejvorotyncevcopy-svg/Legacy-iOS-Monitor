# Legacy iOS Monitor 

Turn your ancient iPad (iOS 6 - iOS 9) into a wireless, full-screen monitor for your Linux/macOS environment. 

Modern screen-sharing tools like Deskreen don't work on legacy iOS due to outdated WebKit and certificate issues. This lightweight Python server bypasses those limits by capturing your screen, performing a fast bilinear resize, and streaming it as a raw **MJPEG feed**. 

Legacy Safari handles MJPEG natively, meaning zero lag, zero heavy JavaScript, and a smooth experience even on A5 chips.

## Features
- **Zero lag:** Real-time streaming optimized for old processors.
- **Full Screen:** Includes Apple web-app tags to run natively without the Safari address bar.
- **No jailbreak required:** Works straight from the browser.

## Installation (Linux / macOS / Termux)

1. Clone the repository:
   ```bash
   git clone [https://github.com/ТВОЙ_НИК/Legacy-iOS-Monitor.git](https://github.com/YOUR_NICKNAME/Legacy-iOS-Monitor.git)
   cd Legacy-iOS-Monitor

```

2. Install the required dependencies:
```bash
pip3 install -r requirements.txt

```


3. Run the server:
```bash
python3 stream.py

```



## How to use on iPad / iPhone

1. Ensure both devices are on the same Wi-Fi network.
2. Find your host computer's local IP address (e.g., `192.168.1.x`).
3. Open Safari on your legacy iOS device and navigate to: `http://<YOUR_IP>:5000/`
4. **Pro-Tip for Full Screen:** Tap the "Share" button in Safari and select **"Add to Home Screen"**. Launch it from your home screen for a seamless, borderless monitor experience!
