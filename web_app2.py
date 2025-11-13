from flask import Flask, render_template, request, jsonify, Response
from morse_converter import MorseConverter
from aes_crypto import AESCrypto
import time
import cv2
import threading
from eye_blink_detector import EyeBlinkDetector
from collections import deque

app = Flask(__name__)
converter = MorseConverter()
crypto = AESCrypto(key_size=256)

# Webcam state
camera = None
camera_lock = threading.Lock()
blink_detector = EyeBlinkDetector()
recording = False
blink_sequence = deque(maxlen=200)
last_blink_time = 0.0
pause_threshold_s = 2.0

@app.route('/')
def index():
	return render_template('index.html')

@app.post('/api/text-to-morse')
def text_to_morse():
	data = request.get_json(force=True)
	text = data.get('text', '')
	start = time.time()
	morse = converter.text_to_morse(text)
	elapsed_ms = int((time.time() - start) * 1000)
	return jsonify({ 'morse': morse, 'chars': len(text), 'morse_len': len(morse), 'time_ms': elapsed_ms })

@app.post('/api/morse-to-text')
def morse_to_text():
	data = request.get_json(force=True)
	morse = data.get('morse', '')
	start = time.time()
	text = converter.morse_to_text(morse)
	elapsed_ms = int((time.time() - start) * 1000)
	return jsonify({ 'text': text, 'chars': len(text), 'morse_len': len(morse), 'time_ms': elapsed_ms })

@app.post('/api/encrypt')
def encrypt():
	data = request.get_json(force=True)
	morse = data.get('morse', '')
	key = data.get('key')
	start = time.time()
	if key:
		crypto.set_key_from_password(key)
		cipher = crypto.encrypt(morse)
	else:
		if crypto.key is None:
			crypto.generate_key()
		if crypto.iv is None:
			crypto.generate_iv()
		cipher = crypto.encrypt(morse)
	elapsed_ms = int((time.time() - start) * 1000)
	return jsonify({ 'cipher': cipher, 'time_ms': elapsed_ms })

@app.post('/api/decrypt')
def decrypt():
	data = request.get_json(force=True)
	cipher = data.get('cipher', '')
	key = data.get('key')
	start = time.time()
	if key:
		crypto.set_key_from_password(key)
	text_morse = crypto.decrypt(cipher)
	text = converter.morse_to_text(text_morse)
	elapsed_ms = int((time.time() - start) * 1000)
	return jsonify({ 'morse': text_morse, 'text': text, 'time_ms': elapsed_ms })

@app.post('/api/camera/start')
def camera_start():
    global camera
    with camera_lock:
        if camera is None:
            camera = cv2.VideoCapture(0)
            if not camera.isOpened():
                camera = None
                return jsonify({ 'ok': False, 'error': 'Could not open camera' }), 500
            # Optimize camera settings for better performance
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            camera.set(cv2.CAP_PROP_FPS, 30)
    return jsonify({ 'ok': True })

@app.post('/api/camera/stop')
def camera_stop():
    global camera
    with camera_lock:
        if camera is not None:
            camera.release()
            camera = None
    return jsonify({ 'ok': True })

@app.get('/stream')
def stream():
    def gen():
        while True:
            with camera_lock:
                cap = camera
            if cap is None:
                time.sleep(0.05)
                continue
            ret, frame = cap.read()
            if not ret:
                continue
            frame = cv2.flip(frame, 1)
            bt = blink_detector.detect_blink(frame)
            # Remove visual effects for better performance
            # ear = blink_detector.get_ear_value(frame)
            # frame = blink_detector.draw_last_landmarks(frame)
            # cv2.putText(frame, f"EAR {ear:.3f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)
            if bt:
                cv2.putText(frame, bt.upper(), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
                # Capture blink events while recording
                global last_blink_time
                if recording:
                    blink_sequence.append(bt)
                    last_blink_time = time.time()
            # Inject pauses between letters while recording
            if recording and last_blink_time and (time.time() - last_blink_time) > pause_threshold_s and len(blink_sequence) > 0 and blink_sequence[-1] != 'pause':
                blink_sequence.append('pause')
                last_blink_time = time.time()
            ret, buf = cv2.imencode('.jpg', frame)
            if not ret:
                continue
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + buf.tobytes() + b'\r\n')
    return Response(gen(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.post('/api/record/start')
def record_start():
    global recording, last_blink_time
    recording = True
    last_blink_time = time.time()
    return jsonify({ 'ok': True })

@app.post('/api/record/stop')
def record_stop():
    global recording
    recording = False
    return jsonify({ 'ok': True })

@app.post('/api/record/clear')
def record_clear():
    blink_sequence.clear()
    return jsonify({ 'ok': True })

@app.get('/api/status')
def status():
    # Build Morse from current sequence
    morse = converter.blink_sequence_to_morse(list(blink_sequence)) if blink_sequence else ''
    text = converter.morse_to_text(morse) if morse else ''
    return jsonify({
        'recording': recording,
        'blinks': len([b for b in blink_sequence if b in ('short','long')]),
        'sequence': list(blink_sequence),
        'morse': morse,
        'text': text,
        'ear_threshold': blink_detector.EAR_THRESHOLD,
        'short_ms': int(blink_detector.short_blink_duration*1000),
        'long_ms': int(blink_detector.long_blink_duration*1000)
    })

@app.post('/api/thresholds')
def thresholds():
    data = request.get_json(force=True)
    ear = float(data.get('ear_threshold', blink_detector.EAR_THRESHOLD))
    short_ms = int(data.get('short_ms', int(blink_detector.short_blink_duration*1000)))
    long_ms = int(data.get('long_ms', int(blink_detector.long_blink_duration*1000)))
    blink_detector.EAR_THRESHOLD = max(0.05, min(0.45, ear))
    blink_detector.short_blink_duration = max(100, short_ms)/1000.0
    blink_detector.long_blink_duration = max(blink_detector.short_blink_duration*2, long_ms/1000.0)
    return jsonify({ 'ok': True })

if __name__ == '__main__':
	app.run(host='0.0.0.0', port=5000, debug=True)
     