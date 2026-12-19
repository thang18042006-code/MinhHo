import wave,sys
from piper_tts import PiperVoice,SynthesisConfig
v=PiperVoice.load("models/vi_VN-vais1000-medium.onnx")
print(v.config)
with wave.open('audio/test.wav','wb') as f:v.synthesize_wav("Mười một giờ đêm. Ngày mai, Linh phải nộp bài. Tiền trọ cũng sắp đến hạn.",f,syn_config=SynthesisConfig(length_scale=1,noise_scale=0.48,noise_w_scale=0.33))
