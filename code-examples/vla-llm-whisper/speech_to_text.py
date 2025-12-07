import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from audio_common_msgs.msg import AudioData # Assuming audio_common_msgs for audio input
import whisper
import numpy as np
import time

class WhisperASRNode(Node):
    def __init__(self):
        super().__init__('whisper_asr_node')
        self.declare_parameter('model_size', 'base')
        self.model_size = self.get_parameter('model_size').get_parameter_value().string_value

        self.get_logger().info(f"Loading Whisper model '{self.model_size}'...")
        try:
            self.model = whisper.load_model(self.model_size)
            self.get_logger().info("Whisper model loaded successfully.")
        except Exception as e:
            self.get_logger().error(f"Failed to load Whisper model: {e}")
            self.model = None # Ensure model is None if loading fails

        self.subscription = self.create_subscription(
            AudioData,
            'audio_in', # Topic for incoming audio data
            self.audio_callback,
            10)
        self.subscription # prevent unused variable warning
        self.text_publisher = self.create_publisher(String, 'transcribed_text', 10)
        self.get_logger().info('Whisper ASR Node initialized. Waiting for audio data on /audio_in...')

    def audio_callback(self, msg: AudioData):
        if self.model is None:
            self.get_logger().warn("Whisper model not loaded, skipping audio processing.")
            return

        # Assuming AudioData.data is raw audio bytes (e.g., 16-bit PCM, 16kHz)
        # Convert bytes to numpy array, then to a format Whisper expects (float32, 16kHz)
        audio_np = np.frombuffer(msg.data, dtype=np.int16).astype(np.float32) / 32768.0

        # Whisper expects 16kHz mono audio. If input is different, resampling might be needed.
        # For simplicity, assuming incoming audio is 16kHz mono.
        
        start_time = time.time()
        try:
            # Pad or trim audio to 30 seconds (Whisper's default chunk size)
            audio_padded = whisper.pad_or_trim(audio_np)
            mel = whisper.log_mel_spectrogram(audio_padded).to(self.model.device)
            result = whisper.decode(self.model, mel, whisper.DecodingOptions(fp16=False)) # Set fp16=True for GPU
            
            transcription_time = time.time() - start_time
            self.get_logger().info(f"Transcription (in {transcription_time:.2f}s): \"{result.text}\" ")
            
            text_msg = String()
            text_msg.data = result.text
            self.text_publisher.publish(text_msg)

        except Exception as e:
            self.get_logger().error(f"Error during transcription: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = WhisperASRNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    # To run this, you would need to:
    # 1. Install Whisper: pip install openai-whisper
    # 2. Have an audio source publishing to /audio_in topic (e.g., a microphone ROS node)
    # 3. Use an AudioData message type.
    main()
