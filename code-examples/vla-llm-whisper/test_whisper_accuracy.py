import sys

def main():
    print("--- Whisper Transcription Accuracy Validation Guide ---")
    print("This script provides a guide for manually validating OpenAI Whisper's transcription accuracy.")

    print("\nPrerequisites:")
    print("1. OpenAI Whisper Python package installed (`pip install openai-whisper`).")
    print("2. A microphone connected and functional on your system.")
    print("3. The `speech_to_text.py` ROS 2 node (`code-examples/vla-llm-whisper/speech_to_text.py`) configured and ready to run.")
    print("4. A ROS 2 node publishing audio data to the `/audio_in` topic (e.g., `audio_common`'s `audio_capture` node).")
    print("5. ROS 2 Humble sourced in your terminal.")

    print("\nManual Validation Steps:")
    print("-------------------------")
    print("1. **Start an Audio Publishing Node:**")
    print("   Launch a ROS 2 node that captures audio from your microphone and publishes it to `/audio_in` (e.g., `ros2 run audio_capture audio_capture_node`).")
    print("\n2. **Start the Whisper ASR Node:**")
    print("   In a separate terminal, launch the Whisper ASR node:")
    print("   `ros2 run vla_llm_whisper_pkg whisper_asr_node`")
    print("   (Note: `vla_llm_whisper_pkg` will be the package name for our `code-examples/vla-llm-whisper` directory after proper ROS 2 package setup.)")
    print("\n3. **Speak Commands and Observe Transcriptions:**")
    print("   *   Speak clearly into your microphone.")
    print("   *   Observe the terminal output of the `whisper_asr_node`. You should see `INFO` messages with the transcribed text.")
    print("   *   You can also listen to the `transcribed_text` topic using `ros2 topic echo /transcribed_text`.")
    print("   *   Test various phrases, including robotic commands (e.g., 'Robot, move forward', 'Pick up the red block').")

    print("\nIf the transcribed text accurately reflects what you spoke, Whisper's integration is functional. (✓)")
    print("If not, check your microphone setup, audio topic, and Whisper model loading in `speech_to_text.py`. (✗)")
    sys.exit(0)

if __name__ == '__main__':
    main()
